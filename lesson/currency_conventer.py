import requests

class MoexSdk():
    MOEX_BASE_URI = 'https://iss.moex.com'

    def __init__(self, data_type = None):
        self.data_type = data_type

    def fetchIndicativeratesSecurities(self, datatype = '', filter = None):
        self.data_type = datatype
        params = None
        if filter is not None:
            params = {"secid": "CAD/RUB"}

        return self.__sendRequest('/iss/statistics/engines/futures/markets/indicativerates/securities', 'get', params)

    def __sendRequest(self, path, http_type, params):
        headers = {}
        url = self.MOEX_BASE_URI + path
        if self.data_type == 'xml':
            url += '.' + self.data_type
            headers['Accept'] = 'application/xml'
        elif self.data_type == 'json':
            url += '.' + self.data_type
            headers['Accept'] = 'application/json'

        if http_type == 'post':
            resp = requests.post(url, headers)
        else:
            resp = requests.get(url, headers)

        if self.data_type == 'json':
            return resp.json()
        else:
            return resp.text

class CurrencyConventer():

    def __init__(self, moexSdk:MoexSdk):
        self.__moexSdk = moexSdk
        self.__currencies: list = []

    def fetchFromMoex(self):
        response = self.__moexSdk.fetchIndicativeratesSecurities('json')
        return self.__convertPairs(response)

    def __convertPairs(self, response):
        # get securities extra info for all currencies
        temp_curr_extra_info = {}
        extra_info_keys = response['securities.list']['columns']
        for item in response['securities.list']['data']:
            item_dict = dict(zip(extra_info_keys, item))
            secid = item_dict.get('secid')
            temp_curr_extra_info[secid] = item_dict

        # get securities info for trade pairs
        curr_dict = {}
        pairs_headers = response['securities']['columns']
        for item in response['securities']['data']:
            item_dict = dict(zip(pairs_headers, item))
            secid = item_dict.get('secid')
            item_dict.update(temp_curr_extra_info.get(secid))
            curr_dict[secid] = item_dict
            break

        return curr_dict

    def get_currency(self, pair):
        pass

moexSdk = MoexSdk()
cc = CurrencyConventer(moexSdk)
resp_data = cc.fetchFromMoex()
print(resp_data)


# keys = ['tradedate', 'tradetime', 'secid', 'rate', 'clearing']
# values = ['2026-05-19', '14:00:00', 'CAD/RUB', 52.6103, 'tc']
# values_list = [['2026-05-19', '14:00:00', 'CAD/RUB', 52.6103, 'tc'], ['2026-05-19', '14:00:00', 'CHF/RUB', 92.1887, 'tc']]
# # curr_dict = dict(zip(keys, values))
# curr_dict = {}
# for item in values_list:
#     item_dict = dict(zip(keys, item))
#     secid = item_dict.get('secid')
#     curr_dict[secid] = item_dict
#
# print(curr_dict)