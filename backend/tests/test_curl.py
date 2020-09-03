# This is example of a backend test
import webtest


server_url = "http://lingvodoc.ispras.ru"


app = webtest.TestApp(server_url)


def test_255():
    # https://github.com/ispras/lingvodoc-react/issues/255
    params = '{"variables":{"clientIdList":[1752]},"query":"query clientList($clientIdList: [Int]!) {\\n  client_list(client_id_list: $clientIdList) } "}'
    res = app.post('/api/graphql',
                   params=params,
                   content_type='application/json')
    assert res.json == {"data": {"client_list": [[1752, 5]]}}
