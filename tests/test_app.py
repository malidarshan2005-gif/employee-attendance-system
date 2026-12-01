from app import app

def test_home_page():
    app.testing = True
    client = app.test_client()

    response = client.get('/')

    assert response.status_code == 200

def test_checkin():
    app.testing = True
    client = app.test_client()

    response = client.post('/checkin', data={
        'employee_name': 'Darshan'
    }, follow_redirects=True)

    assert response.status_code == 200

def test_duplicate_checkin():
    app.testing = True
    client = app.test_client()

    client.post('/checkin', data={
        'employee_name': 'Rahul'
    })

    response = client.post('/checkin', data={
        'employee_name': 'Rahul'
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'already checked in' in response.data.lower()

def test_checkout():
    app.testing = True
    client = app.test_client()

    client.post('/checkin', data={
        'employee_name': 'Amit'
    })

    response = client.post('/checkout', data={
        'employee_name': 'Amit'
    }, follow_redirects=True)

    assert response.status_code == 200

def test_checkout_without_checkin():
    app.testing = True
    client = app.test_client()

    response = client.post('/checkout', data={
        'employee_name': 'Suresh'
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'No active Check In record found for Suresh' in response.data
