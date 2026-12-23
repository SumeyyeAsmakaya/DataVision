
import plotly.express as px


def apply_theme(fig):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#151E30",
        plot_bgcolor="#151E30",
        font_color="#F1F5F9",
        height=500,
        margin=dict(l=40, r=40, t=70, b=40),
        title_font_size=22,
        hoverlabel=dict(
            bgcolor="#30264D",
            font_color="#FFFFFF"
        )
    )

    return fig


def bar_chart(df, x, y, title, color):

    fig = px.bar(
        df,
        x=x,
        y=y,
        title=title,
        color_discrete_sequence=[color]
    )

    return apply_theme(fig)


def pie_chart(df, column, title):

    data = df[column].value_counts().reset_index()
    data.columns = [column, "Frekans"]

    fig = px.pie(
        data,
        names=column,
        values="Frekans",
        title=title,
        hole=0.35,
        color_discrete_sequence=[
            "#8B5CF6",
            "#A78BFA",
            "#6366F1",
            "#C4B5FD",
            "#EC4899",
            "#14B8A6"
        ]
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    return apply_theme(fig)


def line_chart(df, x, y, title, color):

    fig = px.line(
        df.sort_values(by=x),
        x=x,
        y=y,
        title=title,
        markers=True,
        color_discrete_sequence=[color]
    )

    return apply_theme(fig)


def histogram_chart(df, column, title, color, bins):

    fig = px.histogram(
        df,
        x=column,
        nbins=bins,
        title=title,
        color_discrete_sequence=[color]
    )

    fig.update_layout(bargap=0.05)

    return apply_theme(fig)


def scatter_chart(df, x, y, title, color):

    fig = px.scatter(
        df,
        x=x,
        y=y,
        title=title,
        color_discrete_sequence=[color]
    )

    fig.update_traces(
        marker=dict(
            size=11,
            opacity=0.8
        )
    )

    return apply_theme(fig)


def box_chart(df, column, title, color):

    fig = px.box(
        df,
        y=column,
        title=title,
        points="outliers",
        color_discrete_sequence=[color]
    )

    return apply_theme(fig)
