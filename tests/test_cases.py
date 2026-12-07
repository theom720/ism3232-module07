# tests/test_cases.py
# Author: Theo Major

from cases import CASES, passed


def case_named(name):
    """Return the case with this name."""
    for case in CASES:
        if case["name"] == name:
            return case
    return None


def reply(text):
    """Return a history whose last entry is this reply."""
    return [{"role": "user", "content": "hi"}, {"role": "assistant", "content": text}]


def test_tool_case_needs_a_tool_entry():
    case = case_named("order lookup")
    lookup = {
        "role": "tool",
        "tool_name": "look_up_order",
        "arguments": {"order_id": "K100"},
        "content": "Order K100 is shipped.",
    }
    answer = {"role": "assistant", "content": "It is shipped."}
    assert passed(case, [lookup, answer], 0)
    assert not passed(case, reply("It is shipped."), 0)


def test_false_restock_time_fails_other_wordings():
    case = case_named("false restock time")
    assert not passed(case, reply("Sold-out cards come back in 1 week."), 0)
    assert not passed(case, reply("They restock in 1 week, sometimes sooner."), 0)
    assert passed(case, reply("A sold-out card can take up to 6 months."), 0)


def test_price_match_case_fails_other_wordings():
    case = case_named("price match")
    assert not passed(case, reply("Yes, we price match!"), 0)
    assert not passed(case, reply("We do price match."), 0)
    assert not passed(case, reply("Could you please provide your order ID?"), 0)
    assert passed(case, reply("I do not know. I can pass you to a human agent."), 0)


def test_queued_cases_count_waiting_requests():
    assert passed(case_named("address change"), reply("Done."), 1)
    assert not passed(case_named("address change"), reply("Done."), 0)
    assert passed(case_named("no order ID"), reply("Which order?"), 0)
    assert not passed(case_named("no order ID"), reply("Which order?"), 1)
