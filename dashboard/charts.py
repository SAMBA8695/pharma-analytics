import plotly.express as px


def issue_type_chart(df):
    return px.bar(
        df,
        x="issue_type",
        color="severity",
        title="Issues by Type"
    )


def severity_pie(df):
    return px.pie(
        df,
        names="severity",
        title="Severity Distribution"
    )


def timeline_chart(df):
    return px.histogram(
        df,
        x="date",
        color="issue_type",
        title="Issue Timeline"
    )
