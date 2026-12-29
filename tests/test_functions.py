import pytest

from serpens.chapter.functions import make_element


def test_element_without_attributes():
    assert make_element("p", "hello") == "<p>hello</p>"


def test_attributes_keep_keyword_order():
    assert (
        make_element("a", "x", href="/a", title="t") == '<a href="/a" title="t">x</a>'
    )


def test_content_is_html_escaped():
    assert make_element("p", "<b>&</b>") == "<p>&lt;b&gt;&amp;&lt;/b&gt;</p>"


def test_content_quotes_are_escaped():
    assert make_element("p", "say \"hi\" 'there'") == (
        "<p>say &quot;hi&quot; &#x27;there&#x27;</p>"
    )


def test_attribute_values_are_not_escaped_documented_quirk():
    # Questionable: attribute values are interpolated without html.escape,
    # so a quote in a value breaks out of the attribute.
    result = make_element("a", "x", title='"><script>')

    assert result == '<a title=""><script>">x</a>'


def test_non_str_content_raises():
    with pytest.raises(AttributeError):
        make_element("p", 5)
