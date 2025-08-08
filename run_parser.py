from data_parser.parser import Parser



if __name__ == "__main__":
    parser = Parser("https://api.opendota.com/api")
    parser.parse_teams()
    parser.parse_matches()
    
