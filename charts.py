import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

def make_charts(df):
    sns.set_theme(style="whitegrid")
    numeric = df.select_dtypes(include="number").columns.tolist()
    categorical = df.select_dtypes(include=["object", "category"]).columns.tolist()
    if not numeric:
        st.warning("No numerical columns available for charts.")
        return
    value = "Sales" if "Sales" in df.columns else numeric[0]
    category = "Category" if "Category" in df.columns else (categorical[0] if categorical else None)
    col1, col2 = st.columns(2)

    with col1:
        if category:
            fig, ax = plt.subplots()
            df.groupby(category)[value].sum().plot.pie(autopct="%1.1f%%", ax=ax)
            ax.set_title("Pie Chart"); ax.set_ylabel("")
            st.pyplot(fig); plt.close(fig)

        fig, ax = plt.subplots()
        sns.histplot(df[value].dropna(), kde=True, ax=ax)
        ax.set(title="Histogram", xlabel=value, ylabel="Frequency")
        st.pyplot(fig); plt.close(fig)

        if category:
            fig, ax = plt.subplots()
            df.groupby(category)[value].sum().plot(kind="bar", ax=ax)
            ax.set(title="Bar Chart", xlabel=category, ylabel=value)
            plt.xticks(rotation=30, ha="right")
            st.pyplot(fig); plt.close(fig)

        if len(numeric) >= 2:
            fig, ax = plt.subplots()
            sns.scatterplot(data=df, x=numeric[0], y=numeric[1], hue=category if category else None, ax=ax)
            ax.set_title("Scatter Plot")
            st.pyplot(fig); plt.close(fig)

        fig, ax = plt.subplots()
        sns.boxplot(data=df, y=value, ax=ax)
        ax.set(title="Box Plot", ylabel=value)
        st.pyplot(fig); plt.close(fig)

    with col2:
        corr = df[numeric].corr()
        fig, ax = plt.subplots()
        sns.heatmap(corr, annot=True, cmap="Blues", ax=ax)
        ax.set_title("Heatmap")
        st.pyplot(fig); plt.close(fig)

        fig, ax = plt.subplots()
        df[value].reset_index(drop=True).plot(kind="line", ax=ax, label=value)
        ax.set(title="Line Chart", xlabel="Record sequence", ylabel=value)
        ax.legend()
        st.pyplot(fig); plt.close(fig)

        fig, ax = plt.subplots()
        df[value].reset_index(drop=True).plot(kind="area", alpha=.5, ax=ax, label=value)
        ax.set(title="Area Chart", xlabel="Record sequence", ylabel=value)
        ax.legend()
        st.pyplot(fig); plt.close(fig)

        if category:
            fig, ax = plt.subplots()
            sns.countplot(data=df, x=category, ax=ax)
            ax.set(title="Count Plot", xlabel=category, ylabel="Count")
            plt.xticks(rotation=30, ha="right")
            st.pyplot(fig); plt.close(fig)

        fig, ax = plt.subplots()
        sns.violinplot(data=df, y=value, ax=ax)
        ax.set(title="Violin Plot", ylabel=value)
        st.pyplot(fig); plt.close(fig)
