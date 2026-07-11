import os
from typing import Optional

try:
    import chromadb
    from dotenv import load_dotenv
    from llama_index.core import VectorStoreIndex, Settings
    from llama_index.core.node_parser import SentenceSplitter
    from llama_index.vector_stores.chroma import ChromaVectorStore
    from llama_index.embeddings.ollama import OllamaEmbedding
    from llama_index.llms.groq import Groq
    LLAMA_INDEX_AVAILABLE = True
except Exception as exc:
    chromadb = None
    load_dotenv = None
    VectorStoreIndex = None
    Settings = None
    SentenceSplitter = None
    ChromaVectorStore = None
    OllamaEmbedding = None
    Groq = None
    LLAMA_INDEX_AVAILABLE = False
    _IMPORT_ERROR = exc

CHROMA_PATH = "./chroma_db"
if load_dotenv:
    load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if LLAMA_INDEX_AVAILABLE:
    llm = Groq(model="llama-3.1-8b-instant", api_key=GROQ_API_KEY)
    embed_model = OllamaEmbedding(model_name="nomic-embed-text")
    splitter = SentenceSplitter(chunk_size=256, chunk_overlap=20)
    Settings.llm = llm
    Settings.embed_model = embed_model
else:
    llm = None
    embed_model = None
    splitter = None

MOCK_COURSE_DATA = {
    "python": {
        "score": 78,
        "progress": 0.74,
        "weak_chapters": ["Functions", "Object-Oriented Programming"],
        "level": "intermediate",
        "strengths": ["Variables", "Lists", "Loops"],
        "focus": ["Functions", "Classes", "Error handling"],
        "summary": "- Python basics and syntax\n- Data structures and loops\n- Functions and modular code",
        "quiz": [
            "What is the difference between a list and a tuple?",
            "How do you define a function in Python?",
            "What is a class in object-oriented programming?"
        ]
    },
    "droit": {
        "score": 82,
        "progress": 0.8,
        "weak_chapters": ["Responsabilité civile", "Procédure civile"],
        "level": "intermediate",
        "strengths": ["Droit constitutionnel", "Sources du droit"],
        "focus": ["Responsabilité civile", "Procédure civile"],
        "summary": "- Fondements du droit\n- Sources et normes juridiques\n- Structure des procédures",
        "quiz": [
            "Quelles sont les principales sources du droit?",
            "Qu'est-ce qu'une responsabilité civile?",
            "Quel est le rôle d'un tribunal?"
        ]
    },
    "rechercheop": {
        "score": 71,
        "progress": 0.68,
        "weak_chapters": ["Méthodologie", "Analyse critique"],
        "level": "beginner",
        "strengths": ["Recherche documentaire", "Prise de notes"],
        "focus": ["Méthodologie", "Analyse des résultats"],
        "summary": "- Questions de recherche\n- Sources fiables\n- Structuration d'un mémoire",
        "quiz": [
            "Comment formuler une question de recherche?",
            "Pourquoi vérifier les sources?",
            "Comment structurer une conclusion?"
        ]
    },
    "springboot": {
        "score": 74,
        "progress": 0.7,
        "weak_chapters": ["REST Controllers", "Dependency Injection", "Exception Handling"],
        "level": "beginner",
        "strengths": ["Spring Boot basics", "Annotations", "Project structure"],
        "focus": ["REST Controllers", "Services", "Database integration"],
        "summary": "- Spring Boot setup\n- REST APIs\n- Dependency injection and services",
        "quiz": [
            "What is the purpose of @SpringBootApplication?",
            "How do you create a REST controller in Spring Boot?",
            "What is dependency injection?"
        ]
    }
}

MOCK_STUDENT_PROFILES = {
    "student-1": {
        "name": "Maram",
        "course": "python",
        "level": "intermediate",
        "score": 78,
        "progress": 0.74,
        "weak_chapters": ["Functions", "Object-Oriented Programming"],
        "strengths": ["Variables", "Lists", "Loops"],
        "focus": ["Functions", "Classes", "Error handling"],
        "quiz_results": [
            {"question": "What is the difference between a list and a tuple?", "answer": "A tuple is immutable.", "correct": True},
            {"question": "How do you define a function in Python?", "answer": "Using the def keyword.", "correct": False},
            {"question": "What is a class in OOP?", "answer": "A blueprint for objects.", "correct": True}
        ],
        "summary": "- Python basics and syntax\n- Data structures and loops\n- Functions and modular code"
    },
    "student-2": {
        "name": "Samir",
        "course": "droit",
        "level": "intermediate",
        "score": 82,
        "progress": 0.8,
        "weak_chapters": ["Responsabilité civile", "Procédure civile"],
        "strengths": ["Droit constitutionnel", "Sources du droit"],
        "focus": ["Responsabilité civile", "Procédure civile"],
        "quiz_results": [
            {"question": "Quelles sont les principales sources du droit?", "answer": "La Constitution, la loi et la jurisprudence.", "correct": True},
            {"question": "Qu'est-ce qu'une responsabilité civile?", "answer": "Une obligation de réparer un dommage.", "correct": False},
            {"question": "Quel est le rôle d'un tribunal?", "answer": "Juger les litiges.", "correct": True}
        ],
        "summary": "- Fondements du droit\n- Sources et normes juridiques\n- Structure des procédures"
    },
    "student-3": {
        "name": "Leila",
        "course": "springboot",
        "level": "beginner",
        "score": 74,
        "progress": 0.7,
        "weak_chapters": ["REST Controllers", "Dependency Injection", "Exception Handling"],
        "strengths": ["Spring Boot basics", "Annotations", "Project structure"],
        "focus": ["REST Controllers", "Services", "Database integration"],
        "quiz_results": [
            {"question": "What is the purpose of @SpringBootApplication?", "answer": "To bootstrap the Spring Boot application.", "correct": True},
            {"question": "How do you create a REST controller in Spring Boot?", "answer": "Using the @RestController annotation.", "correct": False},
            {"question": "What is dependency injection?", "answer": "Providing dependencies automatically to components.", "correct": True}
        ],
        "summary": "- Spring Boot setup\n- REST APIs\n- Dependency injection and services"
    }
}


def _normalize_course_key(course: str) -> str:
    return (course or "python").lower().replace(" ", "")


def _get_mock_profile(course: str, student_id: Optional[str] = None, student_data: Optional[dict] = None) -> dict:
    course_key = _normalize_course_key(course)
    base = MOCK_COURSE_DATA.get(course_key, MOCK_COURSE_DATA["python"]).copy()

    if student_id:
        student_profile = MOCK_STUDENT_PROFILES.get(student_id)
        if student_profile and student_profile.get("course") == course_key:
            base.update({
                "student_id": student_id,
                "student_name": student_profile.get("name", "Student"),
                "level": student_profile.get("level", base["level"]),
                "score": student_profile.get("score", base["score"]),
                "progress": student_profile.get("progress", base["progress"]),
                "weak_chapters": student_profile.get("weak_chapters", base["weak_chapters"]),
                "strengths": student_profile.get("strengths", base["strengths"]),
                "focus": student_profile.get("focus", base["focus"]),
                "quiz_results": student_profile.get("quiz_results", []),
                "summary": student_profile.get("summary", base["summary"]),
            })

    if student_data:
        if "score" in student_data and student_data["score"] is not None:
            base["score"] = student_data["score"]
        if "progress" in student_data and student_data["progress"] is not None:
            base["progress"] = student_data["progress"]
        if "weak_chapters" in student_data and student_data["weak_chapters"]:
            base["weak_chapters"] = student_data["weak_chapters"]

    return base


def _get_persona_instruction(student_name: str) -> str:
    return (
        f"The current user is {student_name}. Treat this as their personal study session. "
        "Answer as if the student is speaking, using first-person language such as 'I', 'me', and 'my'. "
        "Do not refer to the student as 'she' or 'he'. Use 'I' or 'you' instead."
    )


def _mock_answer(question: str, course: str, student_id: Optional[str] = None, student_data: Optional[dict] = None) -> str:
    profile = _get_mock_profile(course, student_id=student_id, student_data=student_data)
    student_name = profile.get("student_name", "this student")
    return (
        f"Personalized demo answer for {student_name} on '{course}': {question}\n\n"
        f"Current level: {profile['level']}\n"
        f"Suggested score: {profile['score']} / 100\n"
        f"Progress: {int(profile['progress'] * 100)}%\n"
        f"Focus areas: {', '.join(profile['focus'])}."
    )


def _mock_evaluation(course: str, quiz_answers: list, student_id: Optional[str] = None, student_data: Optional[dict] = None) -> str:
    profile = _get_mock_profile(course, student_id=student_id, student_data=student_data)
    answers_text = "\n".join([f"- {a}" for a in quiz_answers]) if quiz_answers else "- No answers provided"
    quiz_history = "\n".join([f"- {item['question']} => {'correct' if item.get('correct') else 'needs work'}" for item in profile.get("quiz_results", [])])
    return (
        f"Mock level evaluation for {profile.get('student_name', 'the student')} on {course}\n"
        f"Level: {profile['level']}\n"
        f"Strengths: {', '.join(profile['strengths'])}\n"
        f"Focus: {', '.join(profile['focus'])}\n\n"
        f"Mock quiz history:\n{quiz_history}\n\n"
        f"Student answers:\n{answers_text}"
    )


def _mock_recommendation(question: str, course: str, student_data: Optional[dict], student_id: Optional[str] = None) -> str:
    profile = _get_mock_profile(course, student_id=student_id, student_data=student_data)
    return (
        f"Personalized recommendation for {profile.get('student_name', 'this student')} on {course}:\n"
        f"- Your current level is {profile['level']}, so focus on {', '.join(profile['focus'])}.\n"
        f"- Keep practicing {', '.join(profile['weak_chapters'])} because these are your main gaps.\n"
        f"- Your recent mock quiz results show you are strongest in {', '.join(profile['strengths'])}."
    )


def _mock_summary(course: str, chapter: Optional[str] = None, student_id: Optional[str] = None) -> str:
    profile = _get_mock_profile(course, student_id=student_id)
    student_name = profile.get("student_name", "this student")
    target = f"chapter '{chapter}'" if chapter else "the course"
    return f"Demo summary for {student_name} on {target}:\n{profile['summary']}"


def _mock_quiz(course: str, chapter: Optional[str] = None, student_id: Optional[str] = None) -> str:
    profile = _get_mock_profile(course, student_id=student_id)
    student_name = profile.get("student_name", "this student")
    target = f"chapter '{chapter}'" if chapter else "the course"
    quiz_lines = [f"{i + 1}. {q}" for i, q in enumerate(profile["quiz"])]
    return f"Demo quiz for {student_name} on {target}:\n" + "\n".join(quiz_lines)


def get_index(course: str):
    """
    Connects to the existing vector database.
    Falls back to mock data when the vector index is unavailable.
    """
    if not LLAMA_INDEX_AVAILABLE or chromadb is None or not llm or not embed_model or not splitter:
        return None

    chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)

    try:
        collection = chroma_client.get_collection(course)
        if collection.count() == 0:
            raise ValueError(f"Collection '{course}' is empty.")
    except Exception as e:
        print(f"[get_index] Error loading collection '{course}': {e}")
        return None

    vector_store = ChromaVectorStore(chroma_collection=collection)

    index = VectorStoreIndex.from_vector_store(
        vector_store,
        embed_model=embed_model,
        transformations=[splitter]
    )
    return index


def ask_question(question: str, course: str, student_id: Optional[str] = None) -> dict:
    index = get_index(course)
    if not index:
        return {
            "answer": _mock_answer(question, course, student_id=student_id),
            "sources": ["mock-data"]
        }

    profile = _get_mock_profile(course, student_id=student_id)
    student_name = profile.get("student_name", "the student")
    student_context = _get_persona_instruction(student_name)

    try:
        chat_engine = index.as_chat_engine(
            chat_mode="condense_plus_context",
            llm=llm,
            verbose=True
        )
        response = chat_engine.chat(f"{student_context}\n\nQuestion: {question}")
    except Exception as e:
        print(f"[ask_question] Chat error: {e}")
        return {"answer": _mock_answer(question, course, student_id=student_id), "sources": ["mock-data"]}

    sources = []
    if hasattr(response, "source_nodes"):
        for node in response.source_nodes:
            if hasattr(node, "metadata") and "file_name" in node.metadata:
                sources.append(node.metadata["file_name"])

    return {
        "answer": str(response),
        "sources": list(set(sources))
    }


def detect_level(course: str, quiz_answers: list, student_id: Optional[str] = None) -> dict:
    profile = _get_mock_profile(course, student_id=student_id)
    student_name = profile.get("student_name", "the student")
    mock_quiz_history = profile.get("quiz_results", [])

    if not mock_quiz_history and not quiz_answers:
        return {"evaluation": _mock_evaluation(course, quiz_answers, student_id=student_id)}

    answer_text = "\n".join([f"- {a}" for a in quiz_answers]) if quiz_answers else "\n".join(
        [f"- {item.get('question', 'Unknown')} => {'correct' if item.get('correct') else 'needs work'}: {item.get('answer', '')}" for item in mock_quiz_history]
    )

    index = get_index(course)
    if not index:
        return {"evaluation": _mock_evaluation(course, quiz_answers or [item.get("answer", "") for item in mock_quiz_history], student_id=student_id)}

    try:
        chat_engine = index.as_chat_engine(
            chat_mode="condense_plus_context",
            llm=llm,
            verbose=True
        )

        prompt = f"""
        {_get_persona_instruction(student_name)}
        This is their personal assessment session.
        Use the student's mock quiz history below as the main evidence for the evaluation.

        Student profile:
        - Name: {student_name}
        - Current level: {profile.get('level', 'unknown')}
        - Strengths: {', '.join(profile.get('strengths', []))}
        - Weak chapters: {', '.join(profile.get('weak_chapters', []))}

        Mock quiz history:
        {answer_text}

        Based on this mock data and the course content, evaluate:
        1. The current level of the student (beginner/intermediate/advanced)
        2. The topics they master well
        3. The topics they should focus on
        """

        response = chat_engine.chat(prompt)
    except Exception as e:
        print(f"[detect_level] Chat error: {e}")
        return {"evaluation": _mock_evaluation(course, quiz_answers or [item.get("answer", "") for item in mock_quiz_history], student_id=student_id)}

    return {"evaluation": str(response)}


def generate_recommendation(question, course, student_data, student_id: Optional[str] = None):
    index = get_index(course)
    if not index:
        return _mock_recommendation(question, course, student_data, student_id=student_id)

    try:
        chat_engine = index.as_chat_engine(
            chat_mode="condense_plus_context",
            llm=llm
        )

        profile = _get_mock_profile(course, student_id=student_id)
        student_name = profile.get("student_name", "the student")
        prompt = f"""
        {_get_persona_instruction(student_name)}
        You are a smart learning assistant for the current student.

        Student profile:
        Name: {student_name}
        Score: {student_data.get('score', 75)}
        Weak chapters: {student_data.get('weak_chapters', [])}
        Progress: {student_data.get('progress', 0.7)}

        Question:
        {question}

        Give personalized and actionable advice as if this student is the one asking.
        """

        response = chat_engine.chat(prompt)
        return str(response)
    except Exception as e:
        print(f"[generate_recommendation] Chat error: {e}")
        return _mock_recommendation(question, course, student_data, student_id=student_id)


def generate_summary(course, chapter: str = None, student_id: Optional[str] = None):
    index = get_index(course)
    if not index:
        return _mock_summary(course, chapter, student_id=student_id)

    try:
        chat_engine = index.as_chat_engine(
            chat_mode="condense_plus_context",
            llm=llm
        )

        target = f"chapter '{chapter}' of the course" if chapter else "the entire course"
        profile = _get_mock_profile(course, student_id=student_id)
        student_name = profile.get("student_name", "the student")
        student_context = f"The learner is {student_name} at level {profile.get('level', 'unknown')} with focus on {', '.join(profile.get('focus', []))}."
        prompt = f"""Summarize the key concepts of {target} for this student.
        {_get_persona_instruction(student_name)}
        {student_context}
        Format your response EXACTLY like this:
        - Use bullet points for each concept
        - Keep each point short and clear (3-5 lines max)
        - Group related points under bold headers
        - Medium length paragraphs
        - No closing remarks"""

        response = chat_engine.chat(prompt)
        return str(response)
    except Exception as e:
        print(f"[generate_summary] Chat error: {e}")
        return _mock_summary(course, chapter, student_id=student_id)


def generate_quiz(course, chapter: str = None, student_id: Optional[str] = None):
    index = get_index(course)
    if not index:
        return _mock_quiz(course, chapter, student_id=student_id)

    try:
        chat_engine = index.as_chat_engine(
            chat_mode="condense_plus_context",
            llm=llm
        )

        target = f"chapter '{chapter}' of the course" if chapter else "the entire course"
        profile = _get_mock_profile(course, student_id=student_id)
        student_name = profile.get("student_name", "the student")
        student_context = f"The learner is {student_name} at level {profile.get('level', 'unknown')} and should practice {', '.join(profile.get('weak_chapters', []))}."
        prompt = f"Generate 3 quiz questions based on {target} for this student. {_get_persona_instruction(student_name)} {student_context} Format as numbered list with clear questions."

        response = chat_engine.chat(prompt)
        return str(response)
    except Exception as e:
        print(f"[generate_quiz] Chat error: {e}")
        return _mock_quiz(course, chapter, student_id=student_id)