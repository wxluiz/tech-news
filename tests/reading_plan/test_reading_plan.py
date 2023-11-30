from tech_news.analyzer.reading_plan import (
    ReadingPlanService,
)  # noqa: F401, E261, E501
import pytest
from unittest.mock import patch, Mock

mock = [
    {"title": "frase 1", "reading_time": 4},
    {"title": "frase 2", "reading_time": 3},
    {"title": "frase 3", "reading_time": 10},
    {"title": "frase 4", "reading_time": 15},
]

expected = {
    "readable": [
        {
            "unfilled_time": 3,
            "chosen_news": [("frase 1", 4), ("frase 2", 3)],
        },
        {"unfilled_time": 0, "chosen_news": [("frase 3", 10)]},
    ],
    "unreadable": [("frase 4", 15)],
}


def test_reading_plan_group_news():
    news = Mock(return_value=mock)

    with pytest.raises(ValueError):
        ReadingPlanService.group_news_for_available_time(-1)

    with patch("tech_news.analyzer.reading_plan.find_news", news) as mock_news:
        assert ReadingPlanService.group_news_for_available_time(10) == expected
        mock_news.assert_called_once()
