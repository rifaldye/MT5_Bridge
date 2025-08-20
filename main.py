import MT5Manager
import time
import json
# Create a manager sink for proper subscription

class UserAccountSink:
    def OnAccountMarginCallEnter(self, account,group):
        print(f">>> OnUserAccount: {account}")
        print(f">>> OnUserAccount: {group}")
        print(f">>> All confirm account attributes: {[attr for attr in dir(account) if not attr.startswith('_')]}")
        print(f">>> All confirm group attributes: {[attr for attr in dir(group) if not attr.startswith('_')]}")

        return 0
    def OnAccountMarginCallLeave(self, account,group):
        print(f">>> OnAccountMarginCallLeave: {account}")
        print(f">>> OnAccountMarginCallLeave: {group}")
        print(f">>> All confirm account attributes: {[attr for attr in dir(account) if not attr.startswith('_')]}")
        print(f">>> All confirm group attributes: {[attr for attr in dir(group) if not attr.startswith('_')]}")
    def OnAccountStopOutEnter(self, account,group):
        print(f">>> OnAccountStopOutEnter: {account}")
        print(f">>> OnAccountStopOutEnter: {group}")
        print(f">>> All confirm account attributes: {[attr for attr in dir(account) if not attr.startswith('_')]}")
        print(f">>> All confirm group attributes: {[attr for attr in dir(group) if not attr.startswith('_')]}")
    def OnAccountStopOutLeave(self, account,group):
        print(f">>> OnAccountStopOutLeave: {account}")
        print(f">>> OnAccountStopOutLeave: {group}")
        print(f">>> All confirm account attributes: {[attr for attr in dir(account) if not attr.startswith('_')]}")
        print(f">>> All confirm group attributes: {[attr for attr in dir(group) if not attr.startswith('_')]}")

        return 0

class UserSink:
    def OnUserAdd(self, user):
        print(f">>> OnUserAdd: {user}")
        print(f">>> All confirm user attributes: {[attr for attr in dir(user) if not attr.startswith('_')]}")
        return 0
    def OnUserUpdate(self, user):
        print(f">>> OnUserUpdate: {user}")
        print(f">>> All confirm user attributes: {[attr for attr in dir(user) if not attr.startswith('_')]}")
        return 0

class DealSink:
    def _extract_deal_data(self, deal):
        """Extract deal data using actual MT5Manager.MTDeal attributes"""
        try:
            deal_data = {
                # Basic Deal Info
                "deal": getattr(deal, 'Deal', None),
                "external_id": getattr(deal, 'ExternalID', None),
                "login": getattr(deal, 'Login', None),
                "dealer": getattr(deal, 'Dealer', None),
                "order": getattr(deal, 'Order', None),
                "position_id": getattr(deal, 'PositionID', None),
                
                # Actions & Types
                "action": getattr(deal, 'Action', None),
                "action_gateway": getattr(deal, 'ActionGateway', None),
                "entry": getattr(deal, 'Entry', None),
                "reason": getattr(deal, 'Reason', None),
                
                # Symbol & Contract Info
                "symbol": getattr(deal, 'Symbol', None),
                "digits": getattr(deal, 'Digits', None),
                "digits_currency": getattr(deal, 'DigitsCurrency', None),
                "contract_size": getattr(deal, 'ContractSize', None),
                "tick_size": getattr(deal, 'TickSize', None),
                "tick_value": getattr(deal, 'TickValue', None),
                
                # Pricing
                "price": getattr(deal, 'Price', None),
                "price_gateway": getattr(deal, 'PriceGateway', None),
                "price_position": getattr(deal, 'PricePosition', None),
                "price_sl": getattr(deal, 'PriceSL', None),
                "price_tp": getattr(deal, 'PriceTP', None),
                
                # Market Data
                "market_ask": getattr(deal, 'MarketAsk', None),
                "market_bid": getattr(deal, 'MarketBid', None),
                "market_last": getattr(deal, 'MarketLast', None),
                
                # Volume
                "volume": getattr(deal, 'Volume', None),
                "volume_ext": getattr(deal, 'VolumeExt', None),
                "volume_closed": getattr(deal, 'VolumeClosed', None),
                "volume_closed_ext": getattr(deal, 'VolumeClosedExt', None),
                "volume_gateway_ext": getattr(deal, 'VolumeGatewayExt', None),
                
                # Financial
                "profit": getattr(deal, 'Profit', None),
                "profit_raw": getattr(deal, 'ProfitRaw', None),
                "commission": getattr(deal, 'Commission', None),
                "storage": getattr(deal, 'Storage', None),
                "fee": getattr(deal, 'Fee', None),
                "value": getattr(deal, 'Value', None),
                
                # Rates
                "rate_profit": getattr(deal, 'RateProfit', None),
                "rate_margin": getattr(deal, 'RateMargin', None),
                
                # Timing
                "time": getattr(deal, 'Time', None),
                "time_msc": getattr(deal, 'TimeMsc', None),
                
                # Metadata
                "expert_id": getattr(deal, 'ExpertID', None),
                "comment": getattr(deal, 'Comment', None),
                "gateway": getattr(deal, 'Gateway', None),
                "flags": getattr(deal, 'Flags', None),
                "modification_flags": getattr(deal, 'ModificationFlags', None),
                
                # Timestamp
                "timestamp": time.time()
            }
            
            # Convert time to readable format
            if deal_data["time"]:
                import datetime
                deal_dt = datetime.datetime.fromtimestamp(deal_data["time"])
                deal_data["time_readable"] = deal_dt.strftime("%Y-%m-%d %H:%M:%S")
            
            if deal_data["time_msc"]:
                import datetime
                deal_dt_msc = datetime.datetime.fromtimestamp(deal_data["time_msc"] / 1000)
                deal_data["time_msc_readable"] = deal_dt_msc.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
                
            return deal_data
        except Exception as e:
            return {"error": str(e), "available_attributes": [attr for attr in dir(deal) if not attr.startswith('_')]}

    def OnDealAdd(self, deal):
        print(f">>> onDealAdd coming")
        deal_data = {
            "event": "OnDealAdd",
            "deal_info": self._extract_deal_data(deal)
        }
        print(">>> Deal Add JSON:")
        print(json.dumps(deal_data, indent=2))
        return 0
        
    def OnDealUpdate(self, deal):
        deal_data = {
            "event": "OnDealUpdate", 
            "deal_info": self._extract_deal_data(deal)
        }
        print(">>> Deal Update JSON:")
        print(json.dumps(deal_data, indent=2))
        return 0
        
    def OnDealDelete(self, deal):
        deal_data = {
            "event": "OnDealDelete",
            "deal_info": self._extract_deal_data(deal)
        }
        print(">>> Deal Delete JSON:")
        print(json.dumps(deal_data, indent=2))
        return 0
        
    def OnDealClean(self, login):
        clean_data = {
            "event": "OnDealClean",
            "login": login,
            "timestamp": time.time()
        }
        print(">>> Deal Clean JSON:")
        print(json.dumps(clean_data, indent=2))
        return 0
        
    def OnDealSync(self):
        sync_data = {
            "event": "OnDealSync",
            "timestamp": time.time()
        }
        print(">>> Deal Sync JSON:")
        print(json.dumps(sync_data, indent=2))
        return 0
        
    def OnDealPerform(self, deal, account, position):
        perform_data = {
            "event": "OnDealPerform",
            "deal_info": self._extract_deal_data(deal),
            "timestamp": time.time()
        }
        print(">>> Deal Perform JSON:")
        print(json.dumps(perform_data, indent=2))
        return 0
        
    def OnDealPerformCloseBy(self, deal, deal_by, account, position):
        close_by_data = {
            "event": "OnDealPerformCloseBy",
            "deal_info": self._extract_deal_data(deal),
            "deal_by_info": self._extract_deal_data(deal_by),
            "timestamp": time.time()
        }
        print(">>> Deal Perform Close By JSON:")
        print(json.dumps(close_by_data, indent=2))
        return 0

class TickSink:
    def OnTick(self, symbol, tick):
        print(f">>> Tick received for symbol: {symbol}")
        print(f">>> Tick Ask: {getattr(tick, 'ask', 'N/A')}")
        print(f">>> Tick Bid: {getattr(tick, 'bid', 'N/A')}")
        print(f">>> Tick Time: {getattr(tick, 'datetime', 'N/A')}")
        print(f">>> Tick Time msc: {getattr(tick, 'datetime_msc', 'N/A')}")
        print(f">>> Flags: {getattr(tick, 'flags', 'N/A')}")
        print(f">>> Last: {getattr(tick, 'last', 'N/A')}")
        print(f">>> Tick Volume: {getattr(tick, 'volume', 'N/A')}")
        print(f">>> Tick Volume Last: {getattr(tick, 'volume_last', 'N/A')}")
        print(f">>> All confirm attributes: {[attr for attr in dir(tick) if not attr.startswith('_')]}")
        return 0
    def OnTickStat(self, tstat):
        print(f">>> OnTickStat: {tstat}")
        return 0
    def HookTick(self, feeder,tick):
        print(f">>> HookTick: {tick}")
        return 0
    def HookTickStat(self, feeder, stat):
        print(f">>> HookTickStat: {stat}")
        return 0

class BookSink:
    def OnBook(self,  book):
        # Get all order book items using items_get()
        try:
            book_items = book.items_get()
            
            # Prepare book data structure
            book_data = {
                "symbol": getattr(book, 'symbol', None),
                "datetime": getattr(book, 'datetime', None),
                "datetime_msc": getattr(book, 'datetime_msc', None),
                "flags": getattr(book, 'flags', None),
                "items_total": getattr(book, 'items_total', None),
                "timestamp": time.time(),
                "bids": [],
                "asks": [],
                "other_items": []
            }
            
            # Process each book item
            for i, item in enumerate(book_items):
                item_type = getattr(item, 'type', None)
                price = getattr(item, 'price', None)
                volume = getattr(item, 'volume', None)
                volume_ext = getattr(item, 'volume_ext', None)
                
                item_data = {
                    "index": i,
                    "type": item_type,
                    "price": price,
                    "volume": volume,
                    "volume_ext": volume_ext
                }
                
                # Categorize by order type
                if item_type in [0, 'ItemBuy', 'ItemBuyMarket']:
                    book_data["bids"].append(item_data)
                elif item_type in [1, 'ItemSell', 'ItemSellMarket']:
                    book_data["asks"].append(item_data)
                else:
                    book_data["other_items"].append(item_data)
            
            # Sort orders for proper market depth display
            book_data["bids"].sort(key=lambda x: x["price"] if x["price"] is not None else 0, reverse=True)  # Highest bid first
            book_data["asks"].sort(key=lambda x: x["price"] if x["price"] is not None else 0)  # Lowest ask first
            
            # Convert to JSON and print
            json_output = json.dumps(book_data, indent=2)
            print(f">>> Order Book JSON for {book_data['symbol']}:")
            print(json_output)
            
        except Exception as e:
            error_data = {
                "error": str(e),
                "symbol": getattr(book, 'symbol', None),
                "available_methods": [attr for attr in dir(book) if not attr.startswith('_')]
            }
            print(f">>> Error JSON:")
            print(json.dumps(error_data, indent=2))
        
        return 0

class ManagerSink:
    # called when manager connects
    def OnConnect(self):
        print(">>> Connected to MT5 Manager API")
        return 0
    
    # called when manager disconnects
    def OnDisconnect(self):
        print(">>> Disconnected from MT5 Manager API")
        return 0
    
    # called if there's an error
    def OnError(self, code, message):
        print(f">>> Error {code}: {message}")
        return 0
    
    # called when a dealer request arrives
    def OnDealerRequest(self, request):
        print(f">>> Dealer request received: {request}")
        # here you could auto-approve or log
        return 0
    def OnDealerAnswer(self,request):
        print(f">>> Dealer answer received: {request}")
        print(f">>> Dealer answer result retcode: {getattr(request, 'retcode', 'N/A')}")
        
        # Extract more details about the order result
        try:
            print(f">>> Request ID: {getattr(request, 'RequestID', 'N/A')}")
            print(f">>> Order ticket: {getattr(request, 'Order', 'N/A')}")
            print(f">>> Volume: {getattr(request, 'Volume', 'N/A')}")
            print(f">>> Symbol: {getattr(request, 'Symbol', 'N/A')}")
            print(f">>> Comment: {getattr(request, 'Comment', 'N/A')}")
            print(f">>> Login: {getattr(request, 'Login', 'N/A')}")
            print(f">>> Action: {getattr(request, 'Action', 'N/A')}")
            print(f">>> Type: {getattr(request, 'Type', 'N/A')}")
            print(f">>> Price Order: {getattr(request, 'PriceOrder', 'N/A')}")
            print(f">>> Source Login: {getattr(request, 'SourceLogin', 'N/A')}")
            
            # Try to get all available attributes
            print(f">>> All attributes: {[attr for attr in dir(request) if not attr.startswith('_')]}")
        except Exception as e:
            print(f">>> Error extracting details: {e}")
        
        return 0
    def OnDealerResult(self,result):
        print(f">>> Dealer request result received: {result}")
        
        # Extract details from MTConfirm object
        try:
            print(f">>> Confirm Retcode: {getattr(result, 'Retcode', 'N/A')}")
            print(f">>> Confirm Flags: {getattr(result, 'Flags', 'N/A')}")
            print(f">>> External ID: {getattr(result, 'ExternalID', 'N/A')}")
            print(f">>> Deal: {getattr(result, 'Deal', 'N/A')}")
            print(f">>> Order: {getattr(result, 'Order', 'N/A')}")
            print(f">>> Volume: {getattr(result, 'Volume', 'N/A')}")
            print(f">>> Price: {getattr(result, 'Price', 'N/A')}")
            
            # Try to get all available attributes
            print(f">>> All confirm attributes: {[attr for attr in dir(result) if not attr.startswith('_')]}")
        except Exception as e:
            print(f">>> Error extracting confirm details: {e}")
        
        return 0
def create_user():
    user = MT5Manager.MTUser(manager)
    user.Group = "demo\\GoTrade"  # Example group
    user.Leverage = 100
    user.FirstName = "John"
    user.LastName = "Doe"
    user.Login = 123446122
    check = manager.UserAdd(user,"Secure123#","Secure123#")
    return check

def deposit_user():
    check = manager.DealerBalance(123446123, 10000, MT5Manager.MTDeal.EnDealAction.DEAL_BALANCE, 'TEST DEPOSIT')
    print(f"Deposit result: {check}")
    return check

def market_order_dealer():
    print("Placing MARKET order...")
    # limit_order()
    req = MT5Manager.MTRequest(manager)
    req.Action     = MT5Manager.MTRequest.EnTradeActions.TA_DEALER_POS_EXECUTE
    req.SourceLogin= 77777                              # dealer login (REQUIRED for dealer actions)
    req.Login      = 123446123                          # client login
    req.Symbol     = "GBPUSD"
    req.Type       = MT5Manager.MTOrder.EnOrderType.OP_SELL   # or OP_SELL
    req.TypeFill   = MT5Manager.MTOrder.EnOrderFilling.ORDER_FILL_RETURN  # or IOC if allowed by symbol FillFlags
    req.Volume     = 10000 * 15
    # req.PriceOrder = 1.0850                               # execution price you’re dealing at
    req.Comment    = "Dealer market buy"

    # Execute the market order
    print("Attempting to place market order...")
    check = manager.DealerSend(req, d_sink)
    print(f"Market order result: {check}")
    print("LastError:", MT5Manager.LastError())
    return check

def market_order_client():
    print("Placing TA_EXCHANGE market order...")
    
    req = MT5Manager.MTRequest(manager)
    
    # TA_EXCHANGE configuration for pure client market order (NO DEALER API)
    req.Action     = MT5Manager.MTRequest.EnTradeActions.TA_EXCHANGE
    req.Login      = 123446123                          # client login only
    req.Symbol     = "EURUSD"                           # Use EURUSD (tested symbol)
    req.Type       = MT5Manager.MTOrder.EnOrderType.OP_BUY
    req.TypeFill   = MT5Manager.MTOrder.EnOrderFilling.ORDER_FILL_RETURN
    req.Volume     = 10000                              # Correct minimum volume (0.1 lot)
    req.Comment    = "Pure client TA_EXCHANGE order"
    
    # Pure client request - NO SourceLogin, NO PriceOrder for market orders
    
    print("Attempting TA_EXCHANGE market order...")
    check = manager.DealerSend(req, d_sink)
    print(f"TA_EXCHANGE result: {check}")
    print("LastError:", MT5Manager.LastError())
    return check

def test_different_market_approaches():
    """Test different market order approaches to find what works"""
    
    print("\n=== Testing Different Market Order Approaches ===")
    
    # Approach 1: TA_EXCHANGE (pure client market order)
    print("\n1. Testing TA_EXCHANGE...")
    req1 = MT5Manager.MTRequest(manager)
    req1.Action = MT5Manager.MTRequest.EnTradeActions.TA_EXCHANGE
    req1.Login = 123446123
    req1.Symbol = "GBPUSD"
    req1.Type = MT5Manager.MTOrder.EnOrderType.OP_BUY
    req1.TypeFill = MT5Manager.MTOrder.EnOrderFilling.ORDER_FILL_RETURN
    req1.Volume = 10000
    req1.Comment = "Test TA_EXCHANGE"
    
    result1 = manager.DealerSend(req1, d_sink)
    print(f"TA_EXCHANGE result: {result1}")
    
    # Approach 2: TA_INSTANT (instant execution)
    print("\n2. Testing TA_INSTANT...")
    req2 = MT5Manager.MTRequest(manager)
    req2.Action = MT5Manager.MTRequest.EnTradeActions.TA_INSTANT
    req2.Login = 123446123
    req2.Symbol = "GBPUSD"
    req2.Type = MT5Manager.MTOrder.EnOrderType.OP_BUY
    req2.TypeFill = MT5Manager.MTOrder.EnOrderFilling.ORDER_FILL_RETURN
    req2.Volume = 10000
    req2.PriceOrder = 1.2500  # Current market estimate
    req2.Comment = "Test TA_INSTANT"
    
    result2 = manager.DealerSend(req2, d_sink)
    print(f"TA_INSTANT result: {result2}")
    
    # Approach 3: TA_REQUEST (request execution)
    print("\n3. Testing TA_REQUEST...")
    req3 = MT5Manager.MTRequest(manager)
    req3.Action = MT5Manager.MTRequest.EnTradeActions.TA_REQUEST
    req3.Login = 123446123
    req3.Symbol = "GBPUSD"
    req3.Type = MT5Manager.MTOrder.EnOrderType.OP_BUY
    req3.TypeFill = MT5Manager.MTOrder.EnOrderFilling.ORDER_FILL_RETURN
    req3.Volume = 10000
    req3.PriceOrder = 1.2500  # Required for TA_REQUEST
    req3.Comment = "Test TA_REQUEST"
    
    result3 = manager.DealerSend(req3, d_sink)
    print(f"TA_REQUEST result: {result3}")
    
    print("\n=== Results Summary ===")
    print(f"TA_EXCHANGE: {result1}")
    print(f"TA_INSTANT:  {result2}")
    print(f"TA_REQUEST:  {result3}")
    
    return result1, result2, result3

def test_different_fill_types():
    """Test different TypeFill options to find what works"""
    
    print("\n=== TESTING: Different Fill Types ===")
    
    # Test 1: ORDER_FILL_RETURN (most permissive)
    print("\n1. Testing ORDER_FILL_RETURN...")
    req1 = MT5Manager.MTRequest(manager)
    req1.Action = MT5Manager.MTRequest.EnTradeActions.TA_EXCHANGE
    req1.Login = 123446123
    req1.Symbol = "EURUSD"
    req1.Type = MT5Manager.MTOrder.EnOrderType.OP_BUY
    req1.Volume = 10000
    req1.TypeFill = MT5Manager.MTOrder.EnOrderFilling.ORDER_FILL_RETURN
    req1.Comment = "Test FILL_RETURN"
    
    result1 = manager.DealerSend(req1, d_sink)
    print(f"FILL_RETURN result: {result1}")
    
    # Test 2: ORDER_FILL_IOC
    print("\n2. Testing ORDER_FILL_IOC...")
    req2 = MT5Manager.MTRequest(manager)
    req2.Action = MT5Manager.MTRequest.EnTradeActions.TA_EXCHANGE
    req2.Login = 123446123
    req2.Symbol = "EURUSD"
    req2.Type = MT5Manager.MTOrder.EnOrderType.OP_BUY
    req2.Volume = 10000
    req2.TypeFill = MT5Manager.MTOrder.EnOrderFilling.ORDER_FILL_IOC
    req2.Comment = "Test FILL_IOC"
    
    result2 = manager.DealerSend(req2, d_sink)
    print(f"FILL_IOC result: {result2}")
    
    # Test 3: No TypeFill specified (let server decide)
    print("\n3. Testing without TypeFill...")
    req3 = MT5Manager.MTRequest(manager)
    req3.Action = MT5Manager.MTRequest.EnTradeActions.TA_EXCHANGE
    req3.Login = 123446123
    req3.Symbol = "EURUSD"
    req3.Type = MT5Manager.MTOrder.EnOrderType.OP_BUY
    req3.Volume = 10000
    # No TypeFill specified
    req3.Comment = "Test no TypeFill"
    
    result3 = manager.DealerSend(req3, d_sink)
    print(f"No TypeFill result: {result3}")
    
    return result1, result2, result3

def check_trading_session():
    """Check if trading is allowed at current time"""
    
    print("\n=== CHECKING: Trading Session ===")
    
    try:
        # Get current server time and trading sessions
        symbol_info = manager.SymbolGet("EURUSD")
        if symbol_info:
            print(f"Symbol EURUSD trading info:")
            print(f"   Trade Mode: {getattr(symbol_info, 'TradeMode', 'N/A')}")
            print(f"   Sessions Start: {getattr(symbol_info, 'SessionsQuotes', 'N/A')}")
            
            # Try to get trading sessions info
            sessions = getattr(symbol_info, 'SessionsTrades', None)
            if sessions:
                print(f"   Trading Sessions: {sessions}")
            
        # Check if market is open using a simple price request
        print("\nTesting if market is open with price request...")
        price_req = MT5Manager.MTRequest(manager)
        price_req.Action = MT5Manager.MTRequest.EnTradeActions.TA_PRICE
        price_req.Login = 123446123
        price_req.Symbol = "EURUSD"
        price_req.Volume = 10000
        
        price_result = manager.DealerSend(price_req, d_sink)
        print(f"Price request result: {price_result}")
        
    except Exception as e:
        print(f"Error checking trading session: {e}")

def check_trading_conditions():
    """Diagnose why orders are failing with retcode 10013"""
    
    print("\n=== DIAGNOSTIC: Trading Conditions ===")
    
    # Check 1: Symbol Information
    print("\n1. Checking GBPUSD symbol...")
    try:
        symbol_info = manager.SymbolGet("GBPUSD")
        if symbol_info:
            print(f"✅ Symbol GBPUSD exists")
            print(f"   Trade Mode: {getattr(symbol_info, 'TradeMode', 'N/A')}")
            print(f"   Trade Execution: {getattr(symbol_info, 'TradeExecution', 'N/A')}")
            print(f"   Fill Flags: {getattr(symbol_info, 'FillFlags', 'N/A')}")
            print(f"   Volume Min: {getattr(symbol_info, 'VolumeMin', 'N/A')}")
            print(f"   Volume Max: {getattr(symbol_info, 'VolumeMax', 'N/A')}")
            print(f"   Volume Step: {getattr(symbol_info, 'VolumeStep', 'N/A')}")
        else:
            print("❌ GBPUSD symbol not found!")
    except Exception as e:
        print(f"❌ Error getting symbol info: {e}")
    
    # Check 2: User Account Details
    print("\n2. Checking user account 123446123...")
    try:
        user_info = manager.UserRequest(123446123)
        if user_info:
            print(f"✅ User account exists")
            print(f"   Login: {user_info.Login}")
            print(f"   Group: {user_info.Group}")
            print(f"   Rights: {getattr(user_info, 'Rights', 'N/A')}")
            print(f"   State: {getattr(user_info, 'State', 'N/A')}")
            
            # Check account balance
            account_info = manager.UserAccountRequest(123446123)
            if account_info:
                print(f"   Balance: {getattr(account_info, 'Balance', 'N/A')}")
                print(f"   Equity: {getattr(account_info, 'Equity', 'N/A')}")
                print(f"   Free Margin: {getattr(account_info, 'MarginFree', 'N/A')}")
            
        else:
            print("❌ User account not found!")
    except Exception as e:
        print(f"❌ Error getting user info: {e}")
    
    # Check 3: Group Settings
    print("\n3. Checking group permissions...")
    try:
        group_info = manager.GroupRequest("demo\\GoTrade")
        if group_info:
            print(f"✅ Group exists: demo\\GoTrade")
            print(f"   Trade Rights: {getattr(group_info, 'TradeRights', 'N/A')}")
            print(f"   Trade Mode: {getattr(group_info, 'TradeMode', 'N/A')}")
        else:
            print("❌ Group demo\\GoTrade not found!")
    except Exception as e:
        print(f"❌ Error getting group info: {e}")
    
    # Check 4: Try Different Symbol
    print("\n4. Testing with EURUSD symbol...")
    try:
        symbol_eur = manager.SymbolGet("EURUSD")
        if symbol_eur:
            print(f"✅ EURUSD symbol exists")
            print(f"   Trade Mode: {getattr(symbol_eur, 'TradeMode', 'N/A')}")
            print(f"   Volume Min: {getattr(symbol_eur, 'VolumeMin', 'N/A')}")
        else:
            print("❌ EURUSD symbol not found!")
    except Exception as e:
        print(f"❌ Error getting EURUSD info: {e}")

def test_correct_volume_order():
    """Test with correct minimum volume requirements"""
    
    print("\n=== TESTING: Correct Volume Order ===")
    
    # Fix 1: Set trading rights for the account
    print("Setting trading rights for account...")
    try:
        user = manager.UserRequest(123446123)
        if user:
            # Enable trading rights (bit flags)
            user.Rights = 31  # All basic rights including trading
            update_result = manager.UserUpdate(user)
            print(f"User rights update: {update_result}")
    except Exception as e:
        print(f"Error updating user rights: {e}")
    
    print("\nTesting TA_EXCHANGE with correct volume...")
    req = MT5Manager.MTRequest(manager)
    req.Action = MT5Manager.MTRequest.EnTradeActions.TA_EXCHANGE
    req.Login = 123446123
    req.Symbol = "EURUSD"
    req.Type = MT5Manager.MTOrder.EnOrderType.OP_BUY
    req.Volume = 10000  # CORRECT: Minimum volume requirement (0.1 lot)
    req.TypeFill = MT5Manager.MTOrder.EnOrderFilling.ORDER_FILL_FOK
    req.Comment = "Corrected volume test"
    
    print(f"Symbol: EURUSD, Volume: 10000 (0.1 lot - minimum required)")
    
    result = manager.DealerSend(req, d_sink)
    print(f"Corrected order result: {result}")
    print("LastError:", MT5Manager.LastError())
    
    return result

def pure_client_market_order():
    """Pure client-side market order without any dealer API elements"""
    
    print("\n=== TESTING: Pure Client Market Order (NO DEALER API) ===")
    
    # Create request without any dealer elements
    req = MT5Manager.MTRequest(manager)
    req.Action = MT5Manager.MTRequest.EnTradeActions.TA_EXCHANGE
    req.Login = 123446123
    req.Symbol = "EURUSD"
    req.Type = MT5Manager.MTOrder.EnOrderType.OP_BUY
    req.TypeFill = MT5Manager.MTOrder.EnOrderFilling.ORDER_FILL_RETURN
    req.Volume = 10000
    req.Comment = "Pure client market order"
    
    # Explicitly ensure NO dealer elements
    # req.SourceLogin = None  # Don't set this at all
    
    print("Request parameters:")
    print(f"  Action: {req.Action} (TA_EXCHANGE)")
    print(f"  Login: {req.Login}")
    print(f"  Symbol: {req.Symbol}")
    print(f"  Volume: {req.Volume}")
    print(f"  Type: {req.Type}")
    print(f"  Comment: {req.Comment}")
    
    # Try alternative methods that might not add SourceLogin automatically
    print("\n1. Testing with TradeRequest (if available)...")
    try:
        # Check if there's a TradeRequest method for client-side trading
        if hasattr(manager, 'TradeRequest'):
            result1 = manager.TradeRequest(req)
            print(f"TradeRequest result: {result1}")
        else:
            print("TradeRequest method not available")
    except Exception as e:
        print(f"TradeRequest error: {e}")
    
    print("\n2. Testing with modified DealerSend...")
    try:
        # Try to clear SourceLogin after DealerSend adds it
        result2 = manager.DealerSend(req, d_sink)
        print(f"Modified DealerSend result: {result2}")
        
        # Check if we can examine/modify the request after sending
        print(f"After send - SourceLogin: {getattr(req, 'SourceLogin', 'Not set')}")
        
    except Exception as e:
        print(f"Modified DealerSend error: {e}")
    
    print("\n3. Testing direct order placement...")
    try:
        # Try using OrderSend if available (more direct client method)
        if hasattr(manager, 'OrderSend'):
            order = MT5Manager.MTOrder(manager)
            order.Login = 123446123
            order.Symbol = "EURUSD"
            order.Type = MT5Manager.MTOrder.EnOrderType.OP_BUY
            order.TypeFill = MT5Manager.MTOrder.EnOrderFilling.ORDER_FILL_RETURN
            order.Volume = 10000
            order.Comment = "Direct order placement"
            
            result3 = manager.OrderSend(order)
            print(f"OrderSend result: {result3}")
        else:
            print("OrderSend method not available")
    except Exception as e:
        print(f"OrderSend error: {e}")
    
    return None

def GetChart():
    try:
        # Get server time
        server_time = manager.TimeServer()
        print(f"Server time: {server_time}")
        
        # Calculate today's start and end times (assuming server_time is Unix timestamp)
        import datetime
        
        # Convert server time to datetime
        server_dt = datetime.datetime.fromtimestamp(server_time)
        print(f"Server datetime: {server_dt}")
        
        # Get today's start (00:00:00) and end (23:59:59)
        today_start = datetime.datetime.combine(server_dt.date(), datetime.time.min)
        today_end = datetime.datetime.combine(server_dt.date(), datetime.time.max)
        
        # Convert back to timestamps
        start_timestamp = int(today_start.timestamp())
        end_timestamp = int(today_end.timestamp())
        
        print(f"Today's range: {today_start} to {today_end}")
        print(f"Timestamp range: {start_timestamp} to {end_timestamp}")
        
        # Request chart data for GBPUSD today
        print("Requesting chart data...")
        chart_data = manager.ChartRequest("GBPUSD", start_timestamp, end_timestamp)
        
        if chart_data:
            print(f"Retrieved {len(chart_data)} chart bars")
            
            # Parse chart data into structured format
            chart_json = {
                "symbol": "GBPUSD",
                "request_time": server_time,
                "period_start": start_timestamp,
                "period_end": end_timestamp,
                "bars_count": len(chart_data),
                "bars": []
            }
            
            # Process each bar
            for i, bar in enumerate(chart_data):
                try:
                    bar_data = {
                        "index": i,
                        "datetime": getattr(bar, 'datetime', None),
                        "open": getattr(bar, 'open', None),
                        "high": getattr(bar, 'high', None),
                        "low": getattr(bar, 'low', None),
                        "close": getattr(bar, 'close', None),
                        "tick_volume": getattr(bar, 'tick_volume', None),
                        "spread": getattr(bar, 'spread', None),
                        "volume": getattr(bar, 'volume', None)
                    }
                    
                    # Convert datetime timestamp to readable format
                    if bar_data["datetime"]:
                        bar_dt = datetime.datetime.fromtimestamp(bar_data["datetime"])
                        bar_data["datetime_readable"] = bar_dt.strftime("%Y-%m-%d %H:%M:%S")
                    
                    chart_json["bars"].append(bar_data)
                    
                except Exception as e:
                    print(f"Error processing bar {i}: {e}")
                    print(f"Bar attributes: {[attr for attr in dir(bar) if not attr.startswith('_')]}")
            
            # Print JSON output
            json_output = json.dumps(chart_json, indent=2)
            print(">>> Chart Data JSON:")
            print(json_output)
            
            # Also print summary statistics
            if chart_json["bars"]:
                opens = [bar["open"] for bar in chart_json["bars"] if bar["open"] is not None]
                highs = [bar["high"] for bar in chart_json["bars"] if bar["high"] is not None]
                lows = [bar["low"] for bar in chart_json["bars"] if bar["low"] is not None]
                closes = [bar["close"] for bar in chart_json["bars"] if bar["close"] is not None]
                volumes = [bar["volume"] for bar in chart_json["bars"] if bar["volume"] is not None]
                
                print("\n>>> Chart Summary:")
                print(f"Total Bars: {len(chart_json['bars'])}")
                if opens:
                    print(f"First Open: {opens[0]}")
                    print(f"Last Close: {closes[-1] if closes else 'N/A'}")
                if highs:
                    print(f"Day High: {max(highs)}")
                if lows:
                    print(f"Day Low: {min(lows)}")
                if volumes:
                    print(f"Total Volume: {sum(volumes)}")
        else:
            print("No chart data received")
            
    except Exception as e:
        error_data = {
            "error": str(e),
            "function": "GetChart",
            "symbol": "GBPUSD"
        }
        print(">>> Chart Error JSON:")
        print(json.dumps(error_data, indent=2))

def get_user_margin():
    print("start to get user margin")
    user_info = manager.UserAccountGet(123446122)
    print(f"user info: {user_info}")
    print(f"user margin: {user_info.Margin}")
    print(f"user margin free: {user_info.MarginFree}")
    print(f"user margin level: {user_info.MarginLevel}")
    print(f"user credit: {user_info.Credit}")
    print(f"user balance: {user_info.Balance}")
    print(f"user equity: {user_info.Equity}")

def limit_order():
    request = MT5Manager.MTRequest(manager)
    request.SourceLogin = 77777  # Manager login
    request.Action = MT5Manager.MTRequest.EnTradeActions.TA_DEALER_ORD_PENDING
    request.Type = MT5Manager.MTOrder.EnOrderType.OP_BUY_LIMIT
    request.TypeTime = MT5Manager.MTOrder.EnOrderTime.ORDER_TIME_GTC
    request.TypeFill = MT5Manager.MTOrder.EnOrderFilling.ORDER_FILL_RETURN
    request.PriceOrder = 1.33  # BUY LIMIT price (below market)
    request.TimeExpiration = 0
    request.Login = 123446123     # Target user account
    request.Volume = 10000        
    request.Symbol = "GBPUSD"
    request.Comment = "TEST BUY LIMIT ORDER"
    
    # Try different approaches to place the order
    print("Attempting to place order...")
    
    # Method 1: Simple DealerSend without sink
    check = manager.DealerSend(request, d_sink)
    print(f"Method 1 - Limit order result: {check}")
    print("LastError:", MT5Manager.LastError())

def modify_order():
    print("start to modify order")
    request = MT5Manager.MTRequest(manager)
    request.SourceLogin = 77777
    request.Action = MT5Manager.MTRequest.EnTradeActions.TA_DEALER_ORD_MODIFY
    request.Type = MT5Manager.MTOrder.EnOrderType.OP_BUY_LIMIT
    request.TypeTime = MT5Manager.MTOrder.EnOrderTime.ORDER_TIME_GTC
    request.TypeFill = MT5Manager.MTOrder.EnOrderFilling.ORDER_FILL_RETURN
    request.Order = 34170182
    request.PriceOrder = 1.32  # BUY LIMIT price (below market)
    request.TimeExpiration = 0
    request.Login = 123446123     # Target user account
    request.Volume = 10000      
    # request.PriceTP =  1.34
    # request.PriceSL =  1.31
    request.Symbol = "GBPUSD"
    request.Comment = "TEST BUY LIMIT ORDER"
    
    check = manager.DealerSend(request, d_sink)
    print(f"modify order success: {check} WITH ERROR: {MT5Manager.LastError()}")
    return check

def modify_position():
    print("start to modify order")
    request = MT5Manager.MTRequest(manager)
    request.SourceLogin = 77777
    request.Action = MT5Manager.MTRequest.EnTradeActions.TA_DEALER_POS_MODIFY
    request.Position = 34170180
    request.Login = 123446123     # Target user account
    request.Symbol = "GBPUSD"
    request.Comment = "TEST MODIFY POSITION"
    
    # ✅ SPECIFY WHAT TO MODIFY - Add Take Profit and Stop Loss (FOR SELL POSITION)
    request.PriceTP = 1.33  # Take Profit level (BELOW current price ~1.35 - profit on SELL)
    request.PriceSL = 1.37  # Stop Loss level (ABOVE current price ~1.35 - cut losses on SELL)
    
    check = manager.DealerSend(request, d_sink)
    print(f"modify order success: {check} WITH ERROR: {MT5Manager.LastError()}")
    return check
def close_position():
    print("Closing SELL position by placing BUY order...")
    req = MT5Manager.MTRequest(manager)
    req.Action     = MT5Manager.MTRequest.EnTradeActions.TA_DEALER_POS_EXECUTE
    req.SourceLogin= 77777                              # dealer login (REQUIRED for dealer actions)
    req.Login      = 123446123                          # client login
    req.Symbol     = "GBPUSD"
    req.Type       = MT5Manager.MTOrder.EnOrderType.OP_BUY   # BUY to close SELL position
    req.TypeFill   = MT5Manager.MTOrder.EnOrderFilling.ORDER_FILL_RETURN
    req.Position   = 34170180                           # Specify which position to close
    req.Volume     = 100000                             # Full volume (1.0 lot = 100000)
    req.Comment    = "Close SELL position"

    # Execute the closing order
    print("Attempting to close position 34170180...")
    check = manager.DealerSend(req, d_sink)
    print(f"Close position result: {check}")
    print("LastError:", MT5Manager.LastError())
    return check

def get_user_open_position():
    try:
        # Get all open orders/positions for the user
        open_orders = manager.OrderRequestOpen(123446123)
        
        if open_orders:
            # Convert to list if single order
            if not isinstance(open_orders, list):
                open_orders = [open_orders]
            
            # Structure the response
            positions_data = {
                "user_login": 123446123,
                "total_positions": len(open_orders),
                "timestamp": time.time(),
                "server_time": manager.TimeServer(),
                "positions": []
            }
            
            # Process each open order/position using the universal decoder
            for i, order in enumerate(open_orders):
                try:
                    # Use the universal decoder to extract all MTOrder attributes
                    order_data = decode_mt5_object(order, add_readable_timestamps=True)
                    
                    # Add index for reference
                    order_data["index"] = i
                    
                    positions_data["positions"].append(order_data)
                    
                except Exception:
                    continue
            
            # Print only the clean JSON
            print(json.dumps(positions_data, indent=2, default=str))
            return positions_data
            
        else:
            empty_result = {"user_login": 123446123, "total_positions": 0, "positions": [], "timestamp": time.time()}
            print(json.dumps(empty_result, indent=2))
            return empty_result
            
    except Exception as e:
        error_result = {"error": str(e), "timestamp": time.time()}
        print(json.dumps(error_result, indent=2))
        return error_result

def get_user_trade_history():
    print("start to get user trade history")
    try:
        # Get all open orders/positions for the user
        trade_history = manager.HistoryRequestByLogins([123446123],0,1755660385)
        print(f"trade history: {trade_history}")
        if trade_history:
            print(json.dumps(trade_history, indent=2, default=str))
            trade_history_data = []
            for trade in trade_history:
                trade_history_data.append(decode_mt5_object(trade, add_readable_timestamps=True))
            print(json.dumps(trade_history_data, indent=2, default=str))
            return trade_history_data
            
        else:
            empty_result = {"user_login": 123446123, "total_positions": 0, "positions": [], "timestamp": time.time()}
            print(json.dumps(empty_result, indent=2))
            return empty_result
            
    except Exception as e:
        error_result = {"error": str(e), "timestamp": time.time()}
        print(json.dumps(error_result, indent=2))
        return error_result

def _camel_to_snake(camel_str):
    """Convert CamelCase to snake_case"""
    import re
    # Insert underscore before uppercase letters (except first character)
    snake_str = re.sub('([a-z0-9])([A-Z])', r'\1_\2', camel_str)
    return snake_str.lower()

def decode_mt5_object(mt5_obj, add_readable_timestamps=True):
    """
    Universal decoder for any MT5 object (MTOrder, MTDeal, MTBook, etc.)
    Automatically extracts all attributes and converts them to JSON-friendly format
    
    Args:
        mt5_obj: Any MT5 object (MTOrder, MTDeal, MTBookItem, etc.)
        add_readable_timestamps: Whether to add human-readable timestamp fields
        
    Returns:
        dict: All object attributes in snake_case format
    """
    import datetime
    
    decoded_data = {}
    
    # Get all non-private attributes
    for attr_name in dir(mt5_obj):
        if not attr_name.startswith('_'):
            try:
                attr_value = getattr(mt5_obj, attr_name)
                # Skip methods/callables
                if not callable(attr_value):
                    # Convert attribute name to snake_case
                    json_key = _camel_to_snake(attr_name)
                    decoded_data[json_key] = attr_value
            except Exception:
                continue
    
    # Add readable timestamps for common time fields
    if add_readable_timestamps:
        time_fields = ['time', 'time_setup', 'time_done', 'time_expiration', 'datetime']
        
        for time_field in time_fields:
            if time_field in decoded_data and decoded_data[time_field] and decoded_data[time_field] > 0:
                try:
                    # Handle millisecond timestamps
                    timestamp = decoded_data[time_field]
                    if time_field.endswith('_msc') or timestamp > 1e12:
                        timestamp = timestamp / 1000
                    
                    readable_time = datetime.datetime.fromtimestamp(timestamp)
                    decoded_data[f"{time_field}_readable"] = readable_time.strftime("%Y-%m-%d %H:%M:%S")
                except Exception:
                    continue
    
    return decoded_data

def get_daily_request():
    print("start to get daily request")
    daily_request = manager.DailyRequest(123446123,0,1755960385)
    print(f"daily request: {daily_request} with error: {MT5Manager.LastError()}")
    return daily_request

def symbol_get():
    print("start to get symbol info")
    symbol_info = manager.SymbolGet("EURUSD")
    print(f"symbol info: {symbol_info}")
    
    # Decode the symbol information into readable format
    if symbol_info:
        symbol_data = decode_mt5_object(symbol_info, add_readable_timestamps=True)
        
        # Add some calculated/helpful values
        symbol_data["symbol_name"] = "GBPUSD"
        symbol_data["timestamp"] = time.time()
        
        # Print the complete symbol data as JSON
        print(">>> Symbol Information JSON:")
        print(json.dumps(symbol_data, indent=2, default=str))
        
        # Print key trading information summary
        print("\n>>> Key Trading Information:")
        print(f"   Symbol: {getattr(symbol_info, 'Symbol', 'N/A')}")
        print(f"   Digits: {getattr(symbol_info, 'Digits', 'N/A')}")
        print(f"   Point: {getattr(symbol_info, 'Point', 'N/A')}")
        print(f"   Contract Size: {getattr(symbol_info, 'ContractSize', 'N/A')}")
        print(f"   Volume Min: {getattr(symbol_info, 'VolumeMin', 'N/A')}")
        print(f"   Volume Max: {getattr(symbol_info, 'VolumeMax', 'N/A')}")
        print(f"   Volume Step: {getattr(symbol_info, 'VolumeStep', 'N/A')}")
        print(f"   Stops Level: {getattr(symbol_info, 'StopsLevel', 'N/A')}")
        print(f"   Freeze Level: {getattr(symbol_info, 'FreezeLevel', 'N/A')}")
        print(f"   Trade Mode: {getattr(symbol_info, 'TradeMode', 'N/A')}")
        print(f"   Fill Flags: {getattr(symbol_info, 'FillFlags', 'N/A')}")
        print(f"   Order Flags: {getattr(symbol_info, 'OrderFlags', 'N/A')}")
        print(f"   Execution Mode: {getattr(symbol_info, 'ExecMode', 'N/A')}")
        print(f"   Spread: {getattr(symbol_info, 'Spread', 'N/A')}")
        print(f"   Tick Size: {getattr(symbol_info, 'TickSize', 'N/A')}")
        print(f"   Tick Value: {getattr(symbol_info, 'TickValue', 'N/A')}")
        
        return symbol_data
    else:
        error_data = {"error": "Symbol not found", "symbol": "GBPUSD", "timestamp": time.time()}
        print(json.dumps(error_data, indent=2))
        return error_data

def get_all_symbol():
    print("start to get all symbol")
    symbol_total = manager.SymbolTotal()
    print(f"symbol total: {symbol_total}")
    for i in range(symbol_total):
        symbol_info = manager.SymbolNext(i)
        print(f"symbol info: {symbol_info}")
        symbol_data = decode_mt5_object(symbol_info, add_readable_timestamps=True)
        print(f"symbol data: {symbol_data}")
    return symbol_data

# create manager interface
manager = MT5Manager.ManagerAPI()
d_sink = ManagerSink()
manager.Subscribe(ManagerSink())

if manager.Connect("mt5dev.icdx.co.id:443", 77777, "!s2aHuBq", 
                    MT5Manager.ManagerAPI.EnPumpModes.PUMP_MODE_FULL, 120000):

    print("Connected to MT5 server successfully")
    # create_user()
    # get_user_margin()

    # get_daily_request()
    # get_user_open_position()
    # get_user_trade_history()
    # modify_order()
    # close_position()
    # print("start to get chart")
    # GetChart() 
    # print("get chart success")

    # print("start to subscribe tick")
    # tick_sink = TickSink()
    # check = manager.TickSubscribe(tick_sink)
    # print(f"subscribe tick success: {check}")
    symbol_get()
    # get_all_symbol()
    # print("start to subscribe user account")
    # user_account_sink = UserAccountSink()
    # check = manager.UserAccountSubscribe(user_account_sink)
    # print(f"subscribe user account success: {check}")

    # print("start to subscribe user")
    # user_sink = UserSink()
    # check = manager.UserSubscribe(user_sink)
    # print(f"subscribe user success: {check}")

    # print("start to subscribe deal")
    # deal_sink = DealSink()
    # check = manager.DealSubscribe(deal_sink)
    # print(f"subscribe deal success: {check}")

    # print("start to subscribe book")
    # book_sink = BookSink()
    # check = manager.BookSubscribeBatch(["GBPUSD","EURUSD","USDJPY","AUDUSD","USDCAD","USDCHF","NZDUSD","XAUUSD","XAGUSD"],book_sink)
    # print(f"subscribe book success: {check}")

    # Step 1: Create user account (ESSENTIAL!)
    # print("Creating user account...")
    # user_created = create_user()
    # if user_created:
    #     print(f"User created successfully: {user_created}")
    # else:
    #     print(f"Failed to create user. Error: {MT5Manager.LastError()}")
    
    # # Step 2: Add balance to user account (ESSENTIAL!)
    # print("Adding balance to user account...")
    # balance_added = deposit_user()
    # if not balance_added:
    #     print(f"Failed to add balance. Error: {MT5Manager.LastError()}")
    
    # Wait for account to be fully created
    # time.sleep(2)
    
    # Step 3: Diagnose trading issues
    # print("Diagnosing why orders fail with retcode 10013...")
    # check_trading_conditions()
    
    # # Step 4: Check trading session
    # check_trading_session()
    
    # # Step 5: Test pure client approach (NO DEALER API)
    # pure_client_market_order()
    # market_order_dealer()
    # GetChart()
    
    # Optional: Test different fill types (these still use dealer API)
    # test_different_fill_types()
    
    # Optional: Test with correct volume and rights (also uses dealer API)
    # test_correct_volume_order()
    
    # Alternative: Test updated TA_EXCHANGE client function
    # print("\n" + "="*50)
    # print("Testing updated market_order_client() function...")
    # market_order_dealer()
    # time.sleep(10)
    # limit_order()
    
    # Optional: Full comparison (uncomment to test all approaches)
    # test_different_market_approaches()
    
    time.sleep(100)
    manager.Disconnect()
    print("Disconnected from MT5 server")
else:
    # failed to connect to the server
    print(f"Failed to connect to server: {MT5Manager.LastError()}")