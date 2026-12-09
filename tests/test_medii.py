import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from medii import este_promovat, media


def test_media_simpla():
    assert media([10, 8]) == 9


def test_media_rotunjita():
    assert media([9, 8, 8]) == 8.33


def test_lista_goala():
    with pytest.raises(ValueError):
        media([])


def test_nota_invalida():
    with pytest.raises(ValueError):
        media([11])


def test_promovat():
    assert este_promovat([5, 7, 9])
    assert not este_promovat([4, 10])
