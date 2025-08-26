from project import extract_website_name, is_valid_date, is_valid_user_name, is_valid_email

def main():
    test_is_valid_user_name()
    test_is_valid_date()
    test_extract_website_name()
    test_is_valid_email()

def test_is_valid_user_name():
    assert is_valid_user_name("Osama Al-Mangathi") == True
    assert is_valid_user_name("Osama Tawfeq Ahmed Al-Mangathi") == True
    assert is_valid_user_name("Osama") == False
    assert is_valid_user_name("Osa ") == False

def test_is_valid_date():
    assert is_valid_date("5-7-2003") == True
    assert is_valid_date("05-07-2003") == True
    assert is_valid_date("32-7-2003") == False
    assert is_valid_date("2-13-2003") == False
    assert is_valid_date("2003-7-5") == False
    assert is_valid_date("2003-7") == False
    assert is_valid_date("cat") == False

def test_extract_website_name():
    assert extract_website_name("https://www.example.com") == "example.com"
    assert extract_website_name("https://example.com") == "example.com"
    assert extract_website_name("http://www.example.com") == "example.com"
    assert extract_website_name("http://example.com") == "example.com"
    assert extract_website_name("example.com") == "example.com"
    assert extract_website_name("App Name") == "App Name"

def test_is_valid_email():
    assert is_valid_email("osama@gmail.com") == True
    assert is_valid_email("osama@gmail.edu") == True
    assert is_valid_email("plapla@plapla.plapla") == True
    assert is_valid_email("osama @gmail.com") == False
    assert is_valid_email("plapla@dfl;") == False
    assert is_valid_email("plapla.plapla") == False
    assert is_valid_email("pla-pl") == False
    assert is_valid_email("plapla") == False


if __name__ == "__main__":
    main()