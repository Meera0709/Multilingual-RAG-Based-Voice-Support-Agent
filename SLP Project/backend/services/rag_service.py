"""
RAG (Retrieval-Augmented Generation) Service using LangChain, FAISS, and Gemini
"""
import logging
import os
from typing import Dict, List
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
import google.generativeai as genai

logger = logging.getLogger(__name__)


class RAGService:
    """
    RAG service with Gemini-powered generation for knowledge base queries
    """
    
    def __init__(self, kb_path: str = "knowledge_base"):
        """
        Initialize RAG service with knowledge base and Gemini
        
        Args:
            kb_path: Path to knowledge base directory
        """
        logger.info("Initializing RAG service with Gemini...")
        
        self.kb_path = kb_path
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        
        # Initialize Gemini for response generation
        api_key = os.getenv("GOOGLE_API_KEY")
        if api_key:
            try:
                genai.configure(api_key=api_key)
                # Try different model names in order of preference
                model_names = [
                    'gemini-2.5-flash',
                    'gemini-1.5-flash-latest',
                    'gemini-1.5-flash',
                    'gemini-pro',
                    'gemini-1.0-pro'
                ]
                
                self.model = None
                for model_name in model_names:
                    try:
                        self.model = genai.GenerativeModel(model_name)
                        # Test the model with a simple prompt
                        test_response = self.model.generate_content("Hi")
                        logger.info(f"Gemini API configured successfully with model: {model_name}")
                        self.use_gemini = True
                        break
                    except Exception as model_error:
                        logger.debug(f"Model {model_name} not available: {str(model_error)}")
                        continue
                
                if self.model is None:
                    logger.warning("No Gemini model available. Using retrieval-only mode.")
                    self.use_gemini = False
                    
            except Exception as e:
                logger.warning(f"Failed to configure Gemini: {str(e)}. Using retrieval-only mode.")
                self.use_gemini = False
        else:
            self.use_gemini = False
            logger.warning("GOOGLE_API_KEY not found. Using retrieval-only mode.")
        
        # Try to load existing vector store
        vector_store_path = os.path.join(kb_path, "vector_store")
        
        if os.path.exists(vector_store_path):
            logger.info("Loading existing vector store...")
            self.vector_store = FAISS.load_local(
                vector_store_path,
                self.embeddings,
                allow_dangerous_deserialization=True
            )
        else:
            logger.info("Creating new vector store from knowledge base...")
            self.vector_store = self._create_vector_store()
        
        logger.info("RAG service initialized successfully")
    
    def _create_vector_store(self) -> FAISS:
        """
        Create vector store from knowledge base documents
        """
        documents = []
        
        # Load FAQ data
        faq_path = os.path.join(self.kb_path, "faqs.txt")
        if os.path.exists(faq_path):
            with open(faq_path, "r", encoding="utf-8") as f:
                content = f.read()
                
            # Split into chunks
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=500,
                chunk_overlap=50,
                separators=["\n\n", "\n", ". ", " ", ""]
            )
            
            chunks = text_splitter.split_text(content)
            documents.extend([Document(page_content=chunk) for chunk in chunks])
        
        # Load product info
        products_path = os.path.join(self.kb_path, "products.txt")
        if os.path.exists(products_path):
            with open(products_path, "r", encoding="utf-8") as f:
                content = f.read()
                
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=500,
                chunk_overlap=50
            )
            
            chunks = text_splitter.split_text(content)
            documents.extend([Document(page_content=chunk) for chunk in chunks])
        
        if not documents:
            logger.warning("No documents found in knowledge base. Creating dummy data.")
            documents = [
                Document(page_content="Welcome to our customer support. How can we help you today?"),
                Document(page_content="For technical support, please provide your order number and description of the issue."),
                Document(page_content="Our business hours are Monday to Friday, 9 AM to 6 PM EST.")
            ]
        
        # Create vector store
        vector_store = FAISS.from_documents(documents, self.embeddings)
        
        # Save for future use
        vector_store_path = os.path.join(self.kb_path, "vector_store")
        os.makedirs(os.path.dirname(vector_store_path), exist_ok=True)
        vector_store.save_local(vector_store_path)
        
        logger.info(f"Vector store created with {len(documents)} documents")
        
        return vector_store
    
    def _generate_with_gemini(self, query: str, context: str) -> str:
        """
        Generate natural response using Gemini based on retrieved context
        
        Args:
            query: User's question
            context: Retrieved context from knowledge base
            
        Returns:
            Generated natural response
        """
        prompt = f"""You are a helpful customer support assistant. Use the following context from our knowledge base to answer the customer's question. 

IMPORTANT INSTRUCTIONS:
- Answer directly and naturally based on the context provided
- If the context contains the answer, provide it in a clear, helpful manner
- Keep the response concise (2-4 sentences)
- Be professional and friendly
- Use the exact information from the context (prices, specifications, policies)
- If the context doesn't fully answer the question, provide what information is available and suggest contacting support for more details
- Do not make up information not present in the context

Context from knowledge base:
{context}

Customer question: {query}

Provide a natural, conversational answer:"""

        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            logger.error(f"Gemini generation error: {str(e)}")
            # Fallback to context if generation fails
            return context.split('\n\n')[0]  # Return first paragraph of context
    
    def query(self, query: str, top_k: int = 3) -> Dict:
        """
        Query the knowledge base with RAG (Retrieval + Generation)
        
        Args:
            query: User query
            top_k: Number of top results to retrieve
            
        Returns:
            Dictionary with answer, sources, and confidence
        """
        try:
            logger.info(f"Querying knowledge base: {query[:50]}...")
            
            # Retrieve relevant documents
            results = self.vector_store.similarity_search_with_score(query, k=top_k)
            
            if not results:
                return {
                    "answer": "I apologize, but I couldn't find relevant information in our knowledge base. Please contact our support team for further assistance.",
                    "sources": [],
                    "confidence": 0.0
                }
            
            # Extract documents and scores
            docs = [doc for doc, score in results]
            scores = [float(score) for doc, score in results]
            
            # Combine top contexts for generation
            combined_context = "\n\n".join([doc.page_content for doc in docs[:3]])
            
            # Generate answer using Gemini or fallback to retrieval
            if self.use_gemini:
                answer = self._generate_with_gemini(query, combined_context)
                logger.info("Generated answer using Gemini")
            else:
                # Fallback: return top result
                answer = docs[0].page_content
                logger.info("Using retrieval-only mode (Gemini not available)")
            
            # Calculate confidence (inverse of distance)
            avg_score = sum(scores) / len(scores)
            confidence = max(0.0, min(1.0, 1.0 / (1.0 + avg_score)))
            
            # Prepare sources
            sources = [
                {
                    "content": doc.page_content[:200],
                    "score": float(score)
                }
                for doc, score in results
            ]
            
            logger.info(f"Query complete. Confidence: {confidence:.2f}")
            
            return {
                "answer": answer,
                "sources": sources,
                "confidence": confidence
            }
        except Exception as e:
            logger.error(f"RAG query error: {str(e)}")
            return {
                "answer": "I apologize, but I'm having trouble accessing our knowledge base right now. Please try again later.",
                "sources": [],
                "confidence": 0.0
            }

