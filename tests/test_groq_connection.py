import sys
import os
from pathlib import Path

# Set working directory to project root
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))
os.chdir(project_root)

from groq import Groq
from src.config.settings import settings


def test_groq_llm_connection():
    """Test Groq LLM API connection and basic completion"""
    try:
        client = Groq(api_key=settings.groq_api_key)
        
        completion = client.chat.completions.create(
            model=settings.llm_model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Say 'Connection successful' if you can read this."}
            ],
            temperature=0.1,
            max_tokens=50
        )
        
        response = completion.choices[0].message.content
        
        print(f"LLM Model: {settings.llm_model}")
        print(f"Response: {response}")
        print("Status: LLM connection successful")
        return True
        
    except Exception as e:
        print(f"LLM connection failed: {str(e)}")
        return False


def test_embedding_service():
    """Test embedding service initialization and basic embedding generation"""
    try:
        from src.services.embeddings_service import embeddings_service
        
        test_texts = ["This is a test sentence.", "Another test sentence."]
        embeddings = embeddings_service.embed_texts(test_texts)
        
        print(f"Embedding Model: sentence-transformers/all-MiniLM-L6-v2")
        print(f"Generated embeddings shape: {embeddings.shape}")
        print(f"Embedding dimension: {embeddings.shape[1]}")
        print("Status: Embedding service successful")
        return True
        
    except Exception as e:
        print(f"Embedding service failed: {str(e)}")
        return False


def run_all_tests():
    """Run all connection tests"""
    print("=" * 60)
    print("Testing Groq Connections")
    print("=" * 60)
    
    print("\n[1/2] Testing LLM Connection...")
    print("-" * 60)
    llm_result = test_groq_llm_connection()
    
    print("\n[2/2] Testing Embedding Service...")
    print("-" * 60)
    embedding_result = test_embedding_service()
    
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    print(f"LLM Connection: {'PASS' if llm_result else 'FAIL'}")
    print(f"Embedding Service: {'PASS' if embedding_result else 'FAIL'}")
    
    if llm_result and embedding_result:
        print("\nAll tests passed successfully")
        return 0
    else:
        print("\nSome tests failed")
        return 1


if __name__ == "__main__":
    exit_code = run_all_tests()
    sys.exit(exit_code)
