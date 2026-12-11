from slack_sdk.models.blocks import DataVisualizationBlock
from slack_sdk.models.blocks.basic_components import (
    DataVisualizationAxisConfig,
    DataVisualizationChart,
    DataVisualizationDataPoint,
    DataVisualizationSegment,
    DataVisualizationSeries,
)


def example01() -> DataVisualizationBlock:
    """
    Displays data visually in pie, bar, area, or line chart formats.
    https://docs.slack.dev/reference/block-kit/blocks/data-visualization-block/

    A sample pie chart payload.
    """
    block = DataVisualizationBlock(
        title="My Favorite Candy Bars",
        chart=DataVisualizationChart(
            type="pie",
            segments=[
                DataVisualizationSegment(
                    label="Kit Kat",
                    value=45,
                ),
                DataVisualizationSegment(
                    label="Twix",
                    value=28,
                ),
                DataVisualizationSegment(
                    label="Crunch",
                    value=18,
                ),
                DataVisualizationSegment(
                    label="Milky Way",
                    value=9,
                ),
            ],
        ),
    )
    return block


def example02() -> DataVisualizationBlock:
    """
    A sample bar chart payload.
    """
    block = DataVisualizationBlock(
        title="My Favorite Pies by Percentage of Tastiness",
        chart=DataVisualizationChart(
            type="bar",
            series=[
                DataVisualizationSeries(
                    name="Pies",
                    data=[
                        DataVisualizationDataPoint(
                            label="Strawberry Rhubarb",
                            value=85,
                        ),
                        DataVisualizationDataPoint(
                            label="Pumpkin",
                            value=70,
                        ),
                        DataVisualizationDataPoint(
                            label="Lemon Meringue",
                            value=72,
                        ),
                        DataVisualizationDataPoint(
                            label="Blueberry",
                            value=90,
                        ),
                        DataVisualizationDataPoint(
                            label="Key Lime",
                            value=56,
                        ),
                    ],
                ),
            ],
            axis_config=DataVisualizationAxisConfig(
                categories=[
                    "Strawberry Rhubarb",
                    "Pumpkin",
                    "Lemon Meringue",
                    "Blueberry",
                    "Key Lime",
                ],
                x_label="Pies",
                y_label="Percentage of Tastiness",
            ),
        ),
    )
    return block


def example03() -> DataVisualizationBlock:
    """
    A sample area chart payload.
    """
    block = DataVisualizationBlock(
        title="Daily Active Users",
        chart=DataVisualizationChart(
            type="area",
            series=[
                DataVisualizationSeries(
                    name="Pied Piper Free Tier",
                    data=[
                        DataVisualizationDataPoint(
                            label="Mon",
                            value=12000,
                        ),
                        DataVisualizationDataPoint(
                            label="Tues",
                            value=13500,
                        ),
                        DataVisualizationDataPoint(
                            label="Wed",
                            value=15200,
                        ),
                        DataVisualizationDataPoint(
                            label="Thurs",
                            value=14800,
                        ),
                        DataVisualizationDataPoint(
                            label="Fri",
                            value=16400,
                        ),
                    ],
                ),
                DataVisualizationSeries(
                    name="Pied Piper Paid Tier",
                    data=[
                        DataVisualizationDataPoint(
                            label="Mon",
                            value=4500,
                        ),
                        DataVisualizationDataPoint(
                            label="Tues",
                            value=4800,
                        ),
                        DataVisualizationDataPoint(
                            label="Wed",
                            value=5100,
                        ),
                        DataVisualizationDataPoint(
                            label="Thurs",
                            value=5600,
                        ),
                        DataVisualizationDataPoint(
                            label="Fri",
                            value=6200,
                        ),
                    ],
                ),
            ],
            axis_config=DataVisualizationAxisConfig(
                categories=["Mon", "Tues", "Wed", "Thurs", "Fri"],
                x_label="Day",
                y_label="Users",
            ),
        ),
    )
    return block


def example04() -> DataVisualizationBlock:
    """
    A sample line chart payload.
    """
    block = DataVisualizationBlock(
        title="Weekly Paper Sales",
        chart=DataVisualizationChart(
            type="line",
            series=[
                DataVisualizationSeries(
                    name="Dunder Mifflin Infinity Website",
                    data=[
                        DataVisualizationDataPoint(
                            label="Week 1",
                            value=32000,
                        ),
                        DataVisualizationDataPoint(
                            label="Week 2",
                            value=35000,
                        ),
                        DataVisualizationDataPoint(
                            label="Week 3",
                            value=29000,
                        ),
                        DataVisualizationDataPoint(
                            label="Week 4",
                            value=41000,
                        ),
                        DataVisualizationDataPoint(
                            label="Week 5",
                            value=45000,
                        ),
                    ],
                ),
                DataVisualizationSeries(
                    name="Dunder Mifflin In-store",
                    data=[
                        DataVisualizationDataPoint(
                            label="Week 1",
                            value=32000,
                        ),
                        DataVisualizationDataPoint(
                            label="Week 2",
                            value=35000,
                        ),
                        DataVisualizationDataPoint(
                            label="Week 3",
                            value=29000,
                        ),
                        DataVisualizationDataPoint(
                            label="Week 4",
                            value=41000,
                        ),
                        DataVisualizationDataPoint(
                            label="Week 5",
                            value=45000,
                        ),
                    ],
                ),
            ],
            axis_config=DataVisualizationAxisConfig(
                categories=["Week 1", "Week 2", "Week 3", "Week 4", "Week 5"],
                x_label="Week",
                y_label="Paper Sales (USD)",
            ),
        ),
    )
    return block
