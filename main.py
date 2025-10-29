import streamlit as st
import json
import os

st.set_page_config(page_title="Science Analyzer Pro", layout="wide")

from document_processor import DocumentProcessor
from agents.concept_analyzer import ConceptAnalyzer
from agents.complexity_evaluator import ComplexityEvaluator
from agents.explanation_generator import ExplanationGenerator
from agents.example_extractor import ExampleExtractor
from agents.method_analyzer import MethodAnalyzer
from agents.practical_applicator import PracticalApplicator


def initialize_components():
    return {
        "doc_processor": DocumentProcessor(),
        "concept_analyzer": ConceptAnalyzer(),
        "complexity_evaluator": ComplexityEvaluator(),
        "explanation_generator": ExplanationGenerator(),
        "example_extractor": ExampleExtractor(),
        "method_analyzer": MethodAnalyzer(),
        "practical_applicator": PracticalApplicator()
    }


components = initialize_components()

st.title("🔬 Science Analyzer Pro")
st.markdown("Система анализа научных статей с 6 AI-агентами")

with st.sidebar:
    st.header("Настройки")
    user_level = st.selectbox("Уровень подготовки", ["Школьник", "Студент", "Эксперт"])

    st.header("Агенты системы")
    st.markdown("""
    - Концепции - ключевые идеи
    - Сложность - оценка уровня  
    - Объяснение - адаптированный текст
    - Примеры - аналогии и кейсы
    - Методы - анализ методик
    - Практика - применение
    """)

uploaded_file = st.file_uploader("Загрузите научную статью (PDF)", type="pdf")

if uploaded_file and user_level:
    temp_path = "temp_upload.pdf"
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getvalue())

    with st.spinner("Извлекаем текст из документа..."):
        raw_text = components["doc_processor"].extract_text_from_pdf(temp_path)
        clean_text = components["doc_processor"].clean_text(raw_text)

        if clean_text:
            st.success(f"Текст извлечен ({len(clean_text)} символов)")

            tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
                "Концепции", "Сложность", "Объяснение",
                "Примеры", "Методы", "Практика"
            ])

            with tab1:
                st.subheader("Анализ ключевых концепций")
                if st.button("Запустить анализ концепций", key="concepts_btn"):
                    with st.spinner("Анализируем основные концепции..."):
                        concepts = components["concept_analyzer"].extract_concepts(clean_text)

                        if concepts:
                            if "error" not in concepts:
                                if "concepts" in concepts and concepts["concepts"]:
                                    st.write("Ключевые концепции:")
                                    for i, concept in enumerate(concepts["concepts"][:5], 1):
                                        st.write(f"{i}. {concept}")

                                st.write("Методы исследования:")
                                if "methods" in concepts and concepts["methods"]:
                                    for method in concepts["methods"][:3]:
                                        st.write(f"- {method}")
                                else:
                                    st.info("Методы исследования не были явно указаны в тексте")

                                if "summary" in concepts:
                                    st.write("Краткое содержание:")
                                    st.info(concepts["summary"])
                            else:
                                st.error(f"Ошибка анализа: {concepts['error']}")

            with tab2:
                st.subheader("Оценка сложности материала")
                if st.button("Оценить сложность", key="complexity_btn"):
                    with st.spinner("Анализируем уровень сложности..."):
                        if 'concepts' not in locals():
                            concepts = components["concept_analyzer"].extract_concepts(clean_text)

                        complexity = components["complexity_evaluator"].evaluate_complexity(concepts)
                        if complexity and "error" not in complexity:
                            if all(key in complexity for key in ['school_level', 'student_level', 'expert_level']):
                                col1, col2, col3 = st.columns(3)
                                with col1:
                                    score = complexity['school_level']
                                    st.metric("Для школьника", f"{score}/10")
                                    st.progress(score / 10)
                                with col2:
                                    score = complexity['student_level']
                                    st.metric("Для студента", f"{score}/10")
                                    st.progress(score / 10)
                                with col3:
                                    score = complexity['expert_level']
                                    st.metric("Для эксперта", f"{score}/10")
                                    st.progress(score / 10)

            with tab3:
                st.subheader("Адаптированное объяснение")
                if st.button("Сгенерировать объяснение", key="explain_btn"):
                    with st.spinner("Создаем объяснение для вашего уровня..."):
                        if 'concepts' not in locals():
                            concepts = components["concept_analyzer"].extract_concepts(clean_text)
                        if 'complexity' not in locals():
                            complexity = components["complexity_evaluator"].evaluate_complexity(concepts)

                        explanation = components["explanation_generator"].generate_explanation(
                            concepts, complexity, user_level, "все основные аспекты"
                        )
                        if explanation:
                            st.write(explanation)

            with tab4:
                st.subheader("Примеры и аналогии")
                if st.button("Найти примеры", key="examples_btn"):
                    with st.spinner("Ищем примеры и аналогии..."):
                        if 'concepts' not in locals():
                            concepts = components["concept_analyzer"].extract_concepts(clean_text)

                        examples = components["example_extractor"].extract_examples(
                            clean_text, concepts, user_level
                        )

                        if examples:
                            if "error" in examples:
                                st.error(f"Ошибка при извлечении примеров: {examples['error']}")
                            else:
                                if "examples_from_text" in examples and examples["examples_from_text"]:
                                    st.write("Примеры из текста:")
                                    for example in examples["examples_from_text"][:3]:
                                        st.write(f"- {example}")

                                if "generated_analogies" in examples and examples["generated_analogies"]:
                                    st.write("Поясняющие аналогии:")
                                    for analogy in examples["generated_analogies"][:3]:
                                        st.write(f"- {analogy}")

            with tab5:
                st.subheader("Анализ методов исследования")
                if st.button("Проанализировать методы", key="methods_btn"):
                    with st.spinner("Анализируем методологию..."):
                        methods = components["method_analyzer"].analyze_methodology(
                            clean_text, user_level
                        )

                        if methods:
                            if "error" in methods:
                                st.error(f"Ошибка при анализе методов: {methods['error']}")
                            else:
                                if "research_methods" in methods and methods["research_methods"]:
                                    st.write("Методы исследования:")
                                    for method_data in methods["research_methods"][:3]:
                                        st.write(f"**{method_data['method']}**")
                                        st.write(f"Описание: {method_data['description']}")
                                        st.write(f"Надежность: {method_data['reliability']}")
                                        if method_data.get('alternatives'):
                                            st.write(f"Альтернативы: {', '.join(method_data['alternatives'][:2])}")
                                        st.write("---")

            with tab6:
                st.subheader("Практическое применение")
                if st.button("Найти применение", key="practice_btn"):
                    with st.spinner("Ищем практическое применение..."):
                        if 'concepts' not in locals():
                            concepts = components["concept_analyzer"].extract_concepts(clean_text)

                        applications = components["practical_applicator"].suggest_applications(
                            concepts, user_level
                        )

                        if applications:
                            if "error" in applications:
                                st.error(f"Ошибка при поиске применений: {applications['error']}")
                            else:
                                if "real_world_applications" in applications and applications[
                                    "real_world_applications"]:
                                    st.write("Применение в реальном мире:")
                                    for app in applications["real_world_applications"][:3]:
                                        st.write(f"- {app}")

                                if "daily_life_connections" in applications and applications["daily_life_connections"]:
                                    st.write("Связи с повседневной жизнью:")
                                    for connection in applications["daily_life_connections"][:3]:
                                        st.write(f"- {connection}")

    if os.path.exists(temp_path):
        os.remove(temp_path)

else:
    st.markdown("""
    Добро пожаловать в Science Analyzer Pro!

    6 специализированных AI-агентов для анализа научных статей:

    - Концепции - Выделяет ключевые идеи и методы
    - Сложность - Оценивает уровень понимания
    - Объяснение - Создает адаптированный текст
    - Примеры - Находит примеры и аналогии
    - Методы - Анализирует методики исследования
    - Практика - Предлагает применение

    Для начала работы загрузите PDF-файл выше.
    """)