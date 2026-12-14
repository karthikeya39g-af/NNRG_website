import re
from typing import Tuple, Optional

class GeneralClassifier:
    """
    A fast, extensible keyword-based classifier to determine if a question 
    belongs to a general knowledge/educational category.
    """
    CATEGORIES = {
        "Programming": {"python", "java", "c++", "c", "javascript", "html", "css", "react", "programming", "coding", "loop", "variable", "function", "array"},
        "Data Structures & Algorithms": {"dsa", "data structure", "algorithm", "tree", "graph", "linked list", "sort", "binary search", "stack", "queue", "hash table", "time complexity"},
        "Machine Learning & AI": {"machine learning", "ml", "artificial intelligence", "ai", "deep learning", "neural network", "data science", "nlp", "computer vision", "model", "training"},
        "Databases": {"dbms", "sql", "nosql", "database", "mysql", "mongodb", "query", "normalization", "relational", "primary key", "foreign key"},
        "Operating Systems": {"operating system", "os", "linux", "windows", "unix", "kernel", "deadlock", "process", "thread", "memory management", "scheduling"},
        "Networking": {"network", "tcp", "udp", "ip", "dns", "http", "https", "router", "switch", "osi model", "topology", "lan", "wan"},
        "Cloud Computing": {"cloud", "aws", "azure", "gcp", "docker", "kubernetes", "virtualization", "iaas", "paas", "saas"},
        "Mathematics": {"math", "calculus", "algebra", "probability", "statistics", "matrix", "integration", "derivative", "theorem"},
        "Career & Interview": {"interview", "placement", "resume", "career", "job", "prepare for", "aptitude", "technical round", "hr round", "internship"}
    }

    @classmethod
    def classify(cls, question: str) -> Tuple[bool, Optional[str]]:
        """
        Returns (is_general, category_name).
        """
        # Clean text: lowercase and remove punctuation
        clean_q = re.sub(r'[^\w\s]', '', question.lower())
        words = set(clean_q.split())
        
        # Check for multi-word exact matches first, then single words
        for category, keywords in cls.CATEGORIES.items():
            for kw in keywords:
                if kw in clean_q:  # catches both single words and multi-word phrases
                    # Basic sanity check: if it's a single short word, ensure it's an exact word match to avoid substring matches
                    if len(kw.split()) == 1 and len(kw) <= 3:
                        if kw in words:
                            return True, category
                    else:
                        return True, category
                        
        return False, None
