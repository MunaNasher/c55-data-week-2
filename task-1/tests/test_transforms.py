"""Tests for the pure transform functions (chapter Task 5).

Write at least 4 tests:
  - test_remove_invalid_drops_empty_names
  - test_clean_fields_normalizes_names
  - test_calculate_revenue_adds_fields
  - test_no_mutation
"""
import pytest
import copy

from src.transforms import (
    calculate_revenue,
    clean_fields,
    filter_zero_quantity,
    remove_invalid,
)


def test_remove_invalid_drops_empty_names():
    # Feed in 3 rows: one valid, one empty, one whitespace-only
    data = [
        {"product_name": "Laptop", "price": "100.0"},
        {"product_name": "", "price": "50.0"},
        {"product_name": "   ", "price": "20.0"},
    ]
    result = remove_invalid(data)
    # Only the first row should survive
    assert len(result) == 1
    assert result[0]["product_name"] == "Laptop"


def test_clean_fields_normalizes_names():
    # Feed a row with messy product_name and uppercase email
    data = [
        {
            "product_name": "  mACbOOk pRo  ", 
            "customer_email": "STEVE@EXAMPLE.COM",
            "category": ""
        }
    ]
    result = clean_fields(data)
    # Assert stripped + title-cased name and lowercase email
    assert result[0]["product_name"] == "Macbook Pro"
    assert result[0]["customer_email"] == "steve@example.com"
    assert result[0]["category"] == "Unknown"


def test_calculate_revenue_adds_fields():
    # Feed a row with price=100, quantity=3
    data = [{"price": "100.0", "quantity": "3"}]
    result = calculate_revenue(data, vat_rate=0.21)
    # Assert output has revenue=300.0 and vat=63.0
    assert result[0]["revenue"] == 300.0
    assert result[0]["vat"] == 63.0


def test_no_mutation():
    # This is the most important test: ensures the original list is unchanged
    original_data = [
        {"product_name": "Phone", "price": "500", "quantity": "2"}
    ]
    # Create a deep copy to compare later
    data_to_test = copy.deepcopy(original_data)
    
    # Run a transform
    clean_fields(data_to_test)
    
    # Assert the data_to_test list is still identical to original_data
    # (Because the function should return a NEW list, not modify the input)
    assert data_to_test == original_data