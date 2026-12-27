---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Amadeus Agentic Access
  operation_count: 56
  slug: amadeus-agentic-access
  summary_line: 56 operations · 10 acting
api_count: 40
apis:
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The airlines API from Amadeus — 1 operation(s) for airlines.
  name: Amadeus Airlines API
  phrasing_intents:
  - id: getairlines
    intent: Look up airline information by code
    question: What is the name and country of an airline with a given IATA code?
  phrasing_ops: 1
  slug: amadeus-airlines-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The airport-ontime-prediction API from Amadeus — 1 operation(s) for airport-ontime-prediction.
  name: Amadeus Airport Ontime Prediction API
  phrasing_intents:
  - id: getAirportOnTimePrediction
    intent: Predict on-time departure rate for an airport
    question: What percentage of flights from an airport depart on time?
  phrasing_ops: 1
  slug: amadeus-airport-ontime-prediction-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The Availibility API from Amadeus — 1 operation(s) for availibility.
  name: Amadeus Availibility API
  phrasing_intents:
  - id: searchFlightAvailabilities
    intent: Find flight availabilities for a journey
    question: What seats are still available on a flight between two cities?
  phrasing_ops: 1
  slug: amadeus-availibility-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The category-rated-areas API from Amadeus — 1 operation(s) for category-rated-areas.
  name: Amadeus Category Rated Areas API
  phrasing_intents:
  - id: get-category-rated-areas
    intent: Get category-rated areas for a location
    question: Which areas around a city centre score highest on categories like food, service and cleanliness?
  phrasing_ops: 1
  slug: amadeus-category-rated-areas-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The checkin-links API from Amadeus — 1 operation(s) for checkin-links.
  name: Amadeus Checkin Links API
  phrasing_intents:
  - id: getCheckinURLs
    intent: List check-in URLs for an airline
    question: Where do passengers check in for a given airline?
  phrasing_ops: 1
  slug: amadeus-checkin-links-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The City API from Amadeus — 1 operation(s) for city.
  name: Amadeus City API
  phrasing_intents:
  - id: GETCities
    intent: Search cities by keyword
    question: How do I find cities starting with a keyword?
  phrasing_ops: 1
  slug: amadeus-city-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The destinations API from Amadeus — 1 operation(s) for destinations.
  name: Amadeus Destinations API
  phrasing_intents:
  - id: airline/destinations
    intent: List destinations served by an airline
    question: Which cities does a given airline fly to?
  phrasing_ops: 1
  slug: amadeus-destinations-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The direct-destinations API from Amadeus — 1 operation(s) for direct-destinations.
  name: Amadeus Direct Destinations API
  phrasing_intents:
  - id: airport/direct-destinations
    intent: Get direct flight routes from an airport
    question: Which cities can I fly to directly from a given airport?
  phrasing_ops: 1
  slug: amadeus-direct-destinations-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The Display SeatMaps API from Amadeus — 1 operation(s) for display seatmaps.
  name: Amadeus Display SeatMaps API
  phrasing_intents:
  - id: getSeatmapFromOrder
    intent: Get seat maps for an order
    question: Can I get the seat maps for a booking order?
  - id: getSeatmapFromFlightOffer
    intent: Get seat maps for a flight offer
    question: Can I get seat maps for a flight offer?
  phrasing_ops: 2
  slug: amadeus-display-seatmaps-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The flight-choice-prediction API from Amadeus — 1 operation(s) for flight-choice-prediction.
  name: Amadeus Flight Choice Prediction API
  phrasing_intents:
  - id: getFlightChoicePredict
    intent: Predict which flight offers a passenger will choose
    question: Can I predict which flight offers a traveler is most likely to book?
  phrasing_ops: 1
  slug: amadeus-flight-choice-prediction-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The flight-dates API from Amadeus — 1 operation(s) for flight-dates.
  name: Amadeus Flight Dates API
  phrasing_intents:
  - id: getFlightDates
    intent: Find the cheapest flight dates between cities
    question: What are the cheapest dates to fly from Madrid to Munich?
  phrasing_ops: 1
  slug: amadeus-flight-dates-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The flight-delay-prediction API from Amadeus — 1 operation(s) for flight-delay-prediction.
  name: Amadeus Flight Delay Prediction API
  phrasing_intents:
  - id: getFlightDelayPrediction
    intent: Predict when a flight is likely to be delayed
    question: How likely is a specific flight to be delayed?
  phrasing_ops: 1
  slug: amadeus-flight-delay-prediction-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The flight-destinations API from Amadeus — 1 operation(s) for flight-destinations.
  name: Amadeus Flight Destinations API
  phrasing_intents:
  - id: getFlightDestinations
    intent: Find the cheapest flight destinations
    question: What are the cheapest destinations I can fly to from Paris?
  phrasing_ops: 1
  slug: amadeus-flight-destinations-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The flights API from Amadeus — 1 operation(s) for flights.
  name: Amadeus Flights API
  phrasing_intents:
  - id: getFlightsStatus
    intent: Get a flight's status by flight number
    question: What is the status of a flight, such as delayed or cancelled?
  phrasing_ops: 1
  slug: amadeus-flights-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: Sentiments about Hotels.
  name: Amadeus Hotel Ratings API
  phrasing_intents:
  - id: getSentimentsByHotelIds
    intent: Get guest sentiment scores for hotels
    question: What do guests say about a set of hotels?
  phrasing_ops: 1
  slug: amadeus-hotel-ratings-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The Hotels API from Amadeus — 3 operation(s) for hotels.
  name: Amadeus Hotels API
  phrasing_intents:
  - id: get-shopping-hotels-by-hotels
    intent: Look up hotels by their Amadeus property code
    question: Can I find a hotel when I already know its 8-character property code?
  - id: get-shopping-hotels-by-city
    intent: Find hotels in a city or airport
    question: How do I find hotels in a city or airport by its code?
  - id: get-shopping-hotels-geocodes
    intent: Find hotels near a latitude and longitude
    question: Can I find hotels within a radius of a GPS coordinate?
  phrasing_ops: 3
  slug: amadeus-hotels-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The OAuth2 Access Token API from Amadeus — 2 operation(s) for oauth2 access token.
  name: Amadeus OAuth2 Access Token API
  phrasing_intents:
  - id: oauth2Token
    intent: Request an OAuth2 access token
    question: How do I get an access token for the Amadeus API?
  - id: getOauth2TokenInfo
    intent: Check an OAuth2 access token
    question: Is a given access token still valid?
  phrasing_ops: 2
  slug: amadeus-oauth2-access-token-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The price-metrics API from Amadeus — 1 operation(s) for price-metrics.
  name: Amadeus Price Metrics API
  phrasing_intents:
  - id: get-itinerary-price-metrics
    intent: Get price metrics for a flight itinerary
    question: What is the cheapest fare for a flight from Paris to Berlin on a given date?
  phrasing_ops: 1
  slug: amadeus-price-metrics-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The recommended-locations API from Amadeus — 1 operation(s) for recommended-locations.
  name: Amadeus Recommended Locations API
  phrasing_intents:
  - id: getRecommendedLocation
    intent: Recommend destinations from a city
    question: What new destinations does the algorithm recommend from a city?
  phrasing_ops: 1
  slug: amadeus-recommended-locations-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The trip-purpose-prediction API from Amadeus — 1 operation(s) for trip-purpose-prediction.
  name: Amadeus Trip Purpose Prediction API
  phrasing_intents:
  - id: getTripPurposePrediction
    intent: Predict the purpose of a trip
    question: Is this trip for business or leisure?
  phrasing_ops: 1
  slug: amadeus-trip-purpose-prediction-api
- baseURL: https://api.amadeus.com/v1
  baseurl_source: contract
  description: Operations for retrieving detailed hotel property content.
  name: Amadeus Hotel Content API
  phrasing_intents:
  - id: getHotelContent
    intent: Get detailed content for hotels
    question: What does a hotel's description, amenities and media look like in Amadeus?
  phrasing_ops: 1
  slug: amadeus-hotel-content-api
- baseURL: https://api.amadeus.com/v1
  baseurl_source: contract
  description: Operations for retrieving hotel media assets including images and videos.
  name: Amadeus Hotel Media API
  phrasing_intents:
  - id: getHotelMedia
    intent: Get images and videos for hotels
    question: How do I get photos of a hotel's rooms, lobby and pool?
  phrasing_ops: 1
  slug: amadeus-hotel-media-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The air-traffic API from Amadeus, for air-traffic.
  name: Amadeus Air Traffic API
  phrasing_intents:
  - id: getAirTraffic
    intent: Get a city's busiest travel periods
    question: When is the busiest travel period for a city?
  - id: getAirTraffic
    intent: Get most booked destinations from a city
    question: Which destinations are most booked from a city?
  - id: getAirTraffic
    intent: Get most traveled destinations from a city
    question: Which destinations do travelers from a city visit most?
  phrasing_ops: 3
  slug: amadeus-air-traffic-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The Booking API from Amadeus, for booking.
  name: Amadeus Booking API
  phrasing_intents:
  - id: createFligtOrders
    intent: Create a flight booking from offers
    question: How do I book a flight from the offers I received?
  - id: getFlightOrder
    intent: Retrieve a flight booking
    question: What are the details of a flight order I created?
  - id: cancelFlightOrder
    intent: Cancel a flight booking
    question: How do I cancel a flight order I made?
  - id: createHotelOrder
    intent: Create a hotel booking from offers
    question: How do I book a hotel room from the offers I received?
  - id: createBooking
    intent: Create a hotel booking from an offer
    question: How do I book a hotel room from a hotel offer?
  - id: createTransferOrder
    intent: Reserve a transfer
    question: How do I reserve a transfer from a transfer offer?
  - id: cancelTransfer
    intent: Cancel a transfer ride
    question: How do I cancel a transfer ride I booked?
  phrasing_ops: 7
  slug: amadeus-booking-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The Location API from Amadeus, for location.
  name: Amadeus Location API
  phrasing_intents:
  - id: getAirportCitySearch
    intent: Search airports and cities by keyword
    question: Which airports and cities match a keyword like Paris?
  - id: getAirportCity
    intent: Get an airport or city by ID
    question: What are the details of a single airport or city?
  - id: getNearestRelevantAirports
    intent: Find airports near a point
    question: Which airports are nearest to a given latitude and longitude?
  phrasing_ops: 3
  slug: amadeus-location-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The Retrieve API from Amadeus, for retrieve.
  name: Amadeus Retrieve API
  phrasing_intents:
  - id: getPointOfInterest
    intent: Get one point of interest by ID
    question: How do I look up a single point of interest by its ID?
  - id: getLocationSafetyRanking
    intent: Get safety information for a location
    question: What is the safety ranking for a city or neighborhood?
  - id: GETActivity
    intent: Get one activity by ID
    question: How do I fetch a single activity record by its ID?
  phrasing_ops: 3
  slug: amadeus-retrieve-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The Search API from Amadeus, for search.
  name: Amadeus Search API
  phrasing_intents:
  - id: gethotels
    intent: Find hotels matching a keyword
    question: Which hotels are available near a keyword I enter?
  - id: getPointsOfInterest
    intent: Find points of interest around a location
    question: What points of interest are near a given latitude and longitude?
  - id: getPointsOfInterestBySquare
    intent: Find points of interest in a bounding box
    question: Can I get points of interest for an area defined by north, west, south and east?
  - id: getSafetyRanking
    intent: Get safety ratings for a location
    question: How safe is a given city or neighborhood according to Amadeus?
  - id: getSafetyRankBySquare
    intent: Get safety ratings for an area
    question: Can I get safety ratings for a whole area rather than a point?
  - id: ListActivities
    intent: Find tours and activities near a location
    question: What tours and activities are available near a given latitude and longitude?
  - id: ListActivitiesBySquare
    intent: Find tours and activities in an area
    question: Can I get tours and activities for an area defined by north, west, south and east?
  phrasing_ops: 7
  slug: amadeus-search-api
- baseURL: https://test.api.amadeus.com/v2
  baseurl_source: declared
  description: The Shopping API from Amadeus, for shopping.
  name: Amadeus Shopping API
  phrasing_intents:
  - id: upsellAirOffers
    intent: Upsell flight offers from existing offers
    question: Can I get upgraded flight offers for a booking I already found?
  - id: quoteAirOffers
    intent: Confirm pricing for flight offers
    question: How do I get the final price for a list of flight offers?
  - id: searchFlightOffers
    intent: Search return flight offers
    question: Which return flights are available from London to Paris next week?
  - id: getFlightOffers
    intent: Search one-way and return flight offers
    question: What flights are available from Boston to Paris on a given date?
  - id: getMultiHotelOffers
    intent: Get hotel offers for a list of properties
    question: What room and price options are available at a set of hotels?
  - id: getOfferPricing
    intent: Get the price of one hotel offer
    question: How much does a specific hotel offer cost?
  - id: getTransferOffers
    intent: Get transfer offers between locations
    question: What airport transfers are available from a pickup location?
  phrasing_ops: 7
  slug: amadeus-shopping-api
arazzos:
- description: Validate an airline code, get on-demand flight status for a flight, then fetch its check-in links.
  name: Amadeus Airline Flight Status and Check-in
  slug: amadeus-airline-flight-status-checkin-workflow
- description: List hotels in a city, then fetch aggregated guest sentiment ratings for them.
  name: Amadeus City Hotels with Ratings
  slug: amadeus-city-hotels-with-ratings-workflow
- description: Resolve a city to its coordinates, list nearby points of interest, then fetch one in detail.
  name: Amadeus City Points of Interest
  slug: amadeus-city-points-of-interest-workflow
- description: Resolve a city to coordinates, score its safety ranking, then rate its area by category.
  name: Amadeus City Safety and Livability
  slug: amadeus-city-safety-and-livability-workflow
- description: Resolve a city to coordinates, list bookable tours and activities nearby, then fetch one in detail.
  name: Amadeus City Tours and Activities
  slug: amadeus-city-tours-and-activities-workflow
- description: List direct destinations from an airport, then search flight offers to the first destination.
  name: Amadeus Direct Destinations Then Search Flights
  slug: amadeus-direct-destinations-search-flights-workflow
- description: Check seat availability for a city pair and date, then search priced flight offers for the same trip.
  name: Amadeus Flight Availability to Offers
  slug: amadeus-flight-availability-to-offers-workflow
- description: Price a flight offer, create the order, then retrieve the persisted order to confirm it.
  name: Amadeus Flight Book and Retrieve Order
  slug: amadeus-flight-book-and-retrieve-order-workflow
- description: Search flight offers, retrieve branded fare upsell options, then price the chosen upsell.
  name: Amadeus Flight Branded Fares Upsell
  slug: amadeus-flight-branded-fares-upsell-workflow
- description: Find inspirational destinations from an origin, get the cheapest dates to one, then search bookable offers.
  name: Amadeus Flight Inspiration to Offers
  slug: amadeus-flight-inspiration-to-offers-workflow
- description: Search flight offers for a trip, then display the seat map for the first offer.
  name: Amadeus Flight Offer Seatmap
  slug: amadeus-flight-offer-seatmap-workflow
- description: Create a flight order from a priced offer, retrieve it, then cancel it to release the booking.
  name: Amadeus Flight Order Cancel Lifecycle
  slug: amadeus-flight-order-cancel-lifecycle-workflow
- description: Search flight offers, confirm the live price of a chosen offer, then create a booked flight order.
  name: Amadeus Flight Search, Price, and Book
  slug: amadeus-flight-search-price-book-workflow
- description: Resolve a city to coordinates, find hotels by geocode, then fetch live offers for the nearest one.
  name: Amadeus Geocode Hotels and Offers
  slug: amadeus-geocode-hotels-and-offers-workflow
- description: Autocomplete a hotel by name, fetch its guest-sentiment rating, then pull its live offers.
  name: Amadeus Hotel Autocomplete, Ratings, and Offers
  slug: amadeus-hotel-autocomplete-ratings-offers-workflow
- description: List hotels in a city, fetch live offers for them, price the chosen offer, then create a hotel order.
  name: Amadeus Hotel Search and Book
  slug: amadeus-hotel-search-and-book-workflow
- description: Find the nearest relevant airport to a coordinate, then search flight offers departing from it.
  name: Amadeus Nearest Airport Flights
  slug: amadeus-nearest-airport-flights-workflow
- description: Resolve origin and destination IATA codes from keywords, then search flight offers between them.
  name: Amadeus Resolve Locations and Search Flights
  slug: amadeus-resolve-locations-and-search-flights-workflow
artifact_total: 2377
asyncapis:
- description: ''
  name: Review
  slug: review
collections:
- collection_type: postman
  name: Airline Code Lookup API
  slug: postman-amadeus-airline-code-lookup
- collection_type: postman
  name: Airline Routes
  slug: postman-amadeus-airline-routes
- collection_type: postman
  name: Airport & City Search
  slug: postman-amadeus-airport-city-search
- collection_type: postman
  name: Airport Nearest Relevant
  slug: postman-amadeus-airport-nearest-relevant
- collection_type: postman
  name: Airport On-Time Performance
  slug: postman-amadeus-airport-on-time-performance
- collection_type: postman
  name: Airport Routes
  slug: postman-amadeus-airport-routes
- collection_type: postman
  name: Amadeus OAuth2 Login
  slug: postman-amadeus-authorization
- collection_type: postman
  name: Branded Fares Upsell
  slug: postman-amadeus-branded-fares-upsell
- collection_type: postman
  name: City Search
  slug: postman-amadeus-city-search
- collection_type: postman
  name: Flight Availibilities Search
  slug: postman-amadeus-flight-availabilities-search
- collection_type: postman
  name: Flight Busiest Traveling Period
  slug: postman-amadeus-flight-busiest-traveling-period
- collection_type: postman
  name: Flight Cheapest Date Search
  slug: postman-amadeus-flight-cheapest-date-search
- collection_type: postman
  name: Flight Check-in Links
  slug: postman-amadeus-flight-checkin-links
- collection_type: postman
  name: Flight Choice Prediction
  slug: postman-amadeus-flight-choice-prediction
- collection_type: postman
  name: Flight Create Orders
  slug: postman-amadeus-flight-create-orders
- collection_type: postman
  name: Flight Delay Prediction
  slug: postman-amadeus-flight-delay-prediction
- collection_type: postman
  name: Flight Inspiration Search
  slug: postman-amadeus-flight-inspiration-search
- collection_type: postman
  name: Flight Most Booked Destinations
  slug: postman-amadeus-flight-most-booked-destinations
- collection_type: postman
  name: Flight Most Traveled Destinations
  slug: postman-amadeus-flight-most-traveled-destinations
- collection_type: postman
  name: Flight Offers Price
  slug: postman-amadeus-flight-offers-price
- collection_type: postman
  name: Flight Offers Search
  slug: postman-amadeus-flight-offers-search
- collection_type: postman
  name: Flight Order Management
  slug: postman-amadeus-flight-order-management
- collection_type: postman
  name: Flight Price Analysis API
  slug: postman-amadeus-flight-price-analysis
- collection_type: postman
  name: Hotel Booking
  slug: postman-amadeus-hotel-booking-v1
- collection_type: postman
  name: Hotel Booking API
  slug: postman-amadeus-hotel-booking
- collection_type: postman
  name: Hotel List
  slug: postman-amadeus-hotel-list
- collection_type: postman
  name: Hotel Name Autocomplete
  slug: postman-amadeus-hotel-name-autocomplete
- collection_type: postman
  name: Hotel Ratings
  slug: postman-amadeus-hotel-ratings
- collection_type: postman
  name: Hotel Search API
  slug: postman-amadeus-hotel-search
- collection_type: postman
  name: Location Score
  slug: postman-amadeus-location-score
- collection_type: postman
  name: On-Demand Flight Status
  slug: postman-amadeus-on-demand-flight-status
- collection_type: postman
  name: Points of Interest
  slug: postman-amadeus-points-of-interest
- collection_type: postman
  name: Safe Place
  slug: postman-amadeus-safe-place
- collection_type: postman
  name: Seatmap Display
  slug: postman-amadeus-seatmap-display
- collection_type: postman
  name: Tours and Activities
  slug: postman-amadeus-tours-and-activities
- collection_type: postman
  name: Transfer Booking
  slug: postman-amadeus-transfer-book
- collection_type: postman
  name: Transfer Management
  slug: postman-amadeus-transfer-management
- collection_type: postman
  name: Transfer Search
  slug: postman-amadeus-transfer-search
- collection_type: postman
  name: Travel Recommendations API
  slug: postman-amadeus-travel-recommendations
- collection_type: postman
  name: Trip Purpose Prediction
  slug: postman-amadeus-trip-purpose-prediction
- collection_type: open
  name: Airline Code Lookup air-traffic API
  slug: open-amadeus-air-traffic-api
- collection_type: open
  name: Airline Code Lookup API
  slug: open-amadeus-airline-code-lookup
- collection_type: open
  name: Airline Routes
  slug: open-amadeus-airline-routes
- collection_type: open
  name: Airline Code Lookup air-traffic airlines API
  slug: open-amadeus-airlines-api
- collection_type: open
  name: Airport & City Search
  slug: open-amadeus-airport-city-search
- collection_type: open
  name: Airport Nearest Relevant
  slug: open-amadeus-airport-nearest-relevant
- collection_type: open
  name: Airport On-Time Performance
  slug: open-amadeus-airport-on-time-performance
- collection_type: open
  name: Airline Code Lookup air-traffic airport-ontime-prediction API
  slug: open-amadeus-airport-ontime-prediction-api
- collection_type: open
  name: Airport Routes
  slug: open-amadeus-airport-routes
- collection_type: open
  name: Amadeus OAuth2 Login
  slug: open-amadeus-authorization
- collection_type: open
  name: Airline Code Lookup air-traffic Availibility API
  slug: open-amadeus-availibility-api
- collection_type: open
  name: Airline Code Lookup air-traffic Booking API
  slug: open-amadeus-booking-api
- collection_type: open
  name: Branded Fares Upsell
  slug: open-amadeus-branded-fares-upsell
- collection_type: open
  name: Airline Code Lookup air-traffic category-rated-areas API
  slug: open-amadeus-category-rated-areas-api
- collection_type: open
  name: Airline Code Lookup air-traffic checkin-links API
  slug: open-amadeus-checkin-links-api
- collection_type: open
  name: Airline Code Lookup air-traffic City API
  slug: open-amadeus-city-api
- collection_type: open
  name: City Search
  slug: open-amadeus-city-search
- collection_type: open
  name: Airline Code Lookup air-traffic destinations API
  slug: open-amadeus-destinations-api
- collection_type: open
  name: Airline Code Lookup air-traffic direct-destinations API
  slug: open-amadeus-direct-destinations-api
- collection_type: open
  name: Airline Code Lookup air-traffic Display SeatMaps API
  slug: open-amadeus-display-seatmaps-api
- collection_type: open
  name: Flight Availibilities Search
  slug: open-amadeus-flight-availabilities-search
- collection_type: open
  name: Flight Busiest Traveling Period
  slug: open-amadeus-flight-busiest-traveling-period
- collection_type: open
  name: Flight Cheapest Date Search
  slug: open-amadeus-flight-cheapest-date-search
- collection_type: open
  name: Flight Check-in Links
  slug: open-amadeus-flight-checkin-links
- collection_type: open
  name: Airline Code Lookup air-traffic flight-choice-prediction API
  slug: open-amadeus-flight-choice-prediction-api
- collection_type: open
  name: Flight Choice Prediction
  slug: open-amadeus-flight-choice-prediction
- collection_type: open
  name: Flight Create Orders
  slug: open-amadeus-flight-create-orders
- collection_type: open
  name: Airline Code Lookup air-traffic flight-dates API
  slug: open-amadeus-flight-dates-api
- collection_type: open
  name: Airline Code Lookup air-traffic flight-delay-prediction API
  slug: open-amadeus-flight-delay-prediction-api
- collection_type: open
  name: Flight Delay Prediction
  slug: open-amadeus-flight-delay-prediction
- collection_type: open
  name: Airline Code Lookup air-traffic flight-destinations API
  slug: open-amadeus-flight-destinations-api
- collection_type: open
  name: Flight Inspiration Search
  slug: open-amadeus-flight-inspiration-search
- collection_type: open
  name: Flight Most Booked Destinations
  slug: open-amadeus-flight-most-booked-destinations
- collection_type: open
  name: Flight Most Traveled Destinations
  slug: open-amadeus-flight-most-traveled-destinations
- collection_type: open
  name: Flight Offers Price
  slug: open-amadeus-flight-offers-price
- collection_type: open
  name: Flight Offers Search
  slug: open-amadeus-flight-offers-search
- collection_type: open
  name: Flight Order Management
  slug: open-amadeus-flight-order-management
- collection_type: open
  name: Flight Price Analysis API
  slug: open-amadeus-flight-price-analysis
- collection_type: open
  name: Airline Code Lookup air-traffic flights API
  slug: open-amadeus-flights-api
- collection_type: open
  name: Hotel Booking
  slug: open-amadeus-hotel-booking-v1
- collection_type: open
  name: Hotel Booking API
  slug: open-amadeus-hotel-booking
- collection_type: open
  name: Hotel List
  slug: open-amadeus-hotel-list
- collection_type: open
  name: Hotel Name Autocomplete
  slug: open-amadeus-hotel-name-autocomplete
- collection_type: open
  name: Airline Code Lookup air-traffic Hotel Ratings API
  slug: open-amadeus-hotel-ratings-api
- collection_type: open
  name: Hotel Ratings
  slug: open-amadeus-hotel-ratings
- collection_type: open
  name: Hotel Search API
  slug: open-amadeus-hotel-search
- collection_type: open
  name: Airline Code Lookup air-traffic Hotels API
  slug: open-amadeus-hotels-api
- collection_type: open
  name: Airline Code Lookup air-traffic location API
  slug: open-amadeus-location-api
- collection_type: open
  name: Location Score
  slug: open-amadeus-location-score
- collection_type: open
  name: Airline Code Lookup air-traffic OAuth2 Access Token API
  slug: open-amadeus-oauth2-access-token-api
- collection_type: open
  name: On-Demand Flight Status
  slug: open-amadeus-on-demand-flight-status
- collection_type: open
  name: Points of Interest
  slug: open-amadeus-points-of-interest
- collection_type: open
  name: Airline Code Lookup air-traffic price-metrics API
  slug: open-amadeus-price-metrics-api
- collection_type: open
  name: Airline Code Lookup air-traffic recommended-locations API
  slug: open-amadeus-recommended-locations-api
- collection_type: open
  name: Airline Code Lookup air-traffic Retrieve API
  slug: open-amadeus-retrieve-api
- collection_type: open
  name: Safe Place
  slug: open-amadeus-safe-place
- collection_type: open
  name: Airline Code Lookup air-traffic Search API
  slug: open-amadeus-search-api
- collection_type: open
  name: Seatmap Display
  slug: open-amadeus-seatmap-display
- collection_type: open
  name: Airline Code Lookup air-traffic Shopping API
  slug: open-amadeus-shopping-api
- collection_type: open
  name: Tours and Activities
  slug: open-amadeus-tours-and-activities
- collection_type: open
  name: Transfer Booking
  slug: open-amadeus-transfer-book
- collection_type: open
  name: Transfer Management
  slug: open-amadeus-transfer-management
- collection_type: open
  name: Transfer Search
  slug: open-amadeus-transfer-search
- collection_type: open
  name: Travel Recommendations API
  slug: open-amadeus-travel-recommendations
- collection_type: open
  name: Airline Code Lookup air-traffic trip-purpose-prediction API
  slug: open-amadeus-trip-purpose-prediction-api
- collection_type: open
  name: Trip Purpose Prediction
  slug: open-amadeus-trip-purpose-prediction
common:
- group: design
  href: https://artifacts.apis.io/amadeus/rules/amadeus-rules.yml
  title: ''
  type: Spectral
  url: rules/amadeus-rules.yml
- group: design
  href: https://artifacts.apis.io/amadeus/rules/amadeus-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amadeus-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/amadeus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amadeus/data-model/amadeus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amadeus-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://amadeus.com/en/policies/security-policy
- group: design
  href: https://artifacts.apis.io/amadeus/errors/amadeus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amadeus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amadeus/conformance/amadeus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amadeus-conformance.yml
- group: other
  href: https://artifacts.apis.io/amadeus/overlays/amadeus-air-traffic-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amadeus-air-traffic-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amadeus/llms/amadeus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amadeus-llms.txt
- group: auth
  href: https://artifacts.apis.io/amadeus/well-known/amadeus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amadeus-security.txt
- group: agent
  href: https://artifacts.apis.io/amadeus/well-known/amadeus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amadeus-well-known.yml
- group: other
  href: https://artifacts.apis.io/amadeus/hosts/amadeus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amadeus-hosts.yml
- group: build
  href: https://artifacts.apis.io/amadeus/integrations/amadeus-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amadeus-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amadeus/vendors/amadeus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amadeus-vendors.yml
- group: build
  href: https://artifacts.apis.io/amadeus/packages/amadeus-packages.yml
  title: ''
  type: Packages
  url: packages/amadeus-packages.yml
- group: auth
  href: https://artifacts.apis.io/amadeus/authentication/amadeus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amadeus-authentication.yml
- group: other
  href: https://artifacts.apis.io/amadeus/capabilities/amadeus-capability-edges.yml
  title: Amadeus Business Capability Map
  type: CapabilityMap
  url: capabilities/amadeus-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amadeus/agentic-access/amadeus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amadeus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amadeus/security/amadeus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amadeus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amadeus/security/amadeus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amadeus-domain-security.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amadeus/overview
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-airline-flight-status-checkin-workflow.yml
  title: Amadeus Airline Flight Status and Check-in
  type: Arazzo
  url: arazzo/amadeus-airline-flight-status-checkin-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-city-hotels-with-ratings-workflow.yml
  title: Amadeus City Hotels with Ratings
  type: Arazzo
  url: arazzo/amadeus-city-hotels-with-ratings-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-city-points-of-interest-workflow.yml
  title: Amadeus City Points of Interest
  type: Arazzo
  url: arazzo/amadeus-city-points-of-interest-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-city-safety-and-livability-workflow.yml
  title: Amadeus City Safety and Livability
  type: Arazzo
  url: arazzo/amadeus-city-safety-and-livability-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-city-tours-and-activities-workflow.yml
  title: Amadeus City Tours and Activities
  type: Arazzo
  url: arazzo/amadeus-city-tours-and-activities-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-direct-destinations-search-flights-workflow.yml
  title: Amadeus Direct Destinations Then Search Flights
  type: Arazzo
  url: arazzo/amadeus-direct-destinations-search-flights-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-flight-availability-to-offers-workflow.yml
  title: Amadeus Flight Availability to Offers
  type: Arazzo
  url: arazzo/amadeus-flight-availability-to-offers-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-flight-book-and-retrieve-order-workflow.yml
  title: Amadeus Flight Book and Retrieve Order
  type: Arazzo
  url: arazzo/amadeus-flight-book-and-retrieve-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-flight-branded-fares-upsell-workflow.yml
  title: Amadeus Flight Branded Fares Upsell
  type: Arazzo
  url: arazzo/amadeus-flight-branded-fares-upsell-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-flight-inspiration-to-offers-workflow.yml
  title: Amadeus Flight Inspiration to Offers
  type: Arazzo
  url: arazzo/amadeus-flight-inspiration-to-offers-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-flight-offer-seatmap-workflow.yml
  title: Amadeus Flight Offer Seatmap
  type: Arazzo
  url: arazzo/amadeus-flight-offer-seatmap-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-flight-order-cancel-lifecycle-workflow.yml
  title: Amadeus Flight Order Cancel Lifecycle
  type: Arazzo
  url: arazzo/amadeus-flight-order-cancel-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-flight-search-price-book-workflow.yml
  title: Amadeus Flight Search, Price, and Book
  type: Arazzo
  url: arazzo/amadeus-flight-search-price-book-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-geocode-hotels-and-offers-workflow.yml
  title: Amadeus Geocode Hotels and Offers
  type: Arazzo
  url: arazzo/amadeus-geocode-hotels-and-offers-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-hotel-autocomplete-ratings-offers-workflow.yml
  title: Amadeus Hotel Autocomplete, Ratings, and Offers
  type: Arazzo
  url: arazzo/amadeus-hotel-autocomplete-ratings-offers-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-hotel-search-and-book-workflow.yml
  title: Amadeus Hotel Search and Book
  type: Arazzo
  url: arazzo/amadeus-hotel-search-and-book-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-nearest-airport-flights-workflow.yml
  title: Amadeus Nearest Airport Flights
  type: Arazzo
  url: arazzo/amadeus-nearest-airport-flights-workflow.yml
- group: design
  href: https://artifacts.apis.io/amadeus/arazzo/amadeus-resolve-locations-and-search-flights-workflow.yml
  title: Amadeus Resolve Locations and Search Flights
  type: Arazzo
  url: arazzo/amadeus-resolve-locations-and-search-flights-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://amadeus.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.amadeus.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amadeus4dev
- group: build
  title: Amadeus IT Group
  type: GitHubOrganization
  url: https://github.com/AmadeusITGroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amadeus
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AmadeusITGroup
- group: start
  title: ''
  type: Signup
  url: https://developers.amadeus.com/register
- group: start
  title: My Apps
  type: Console
  url: https://developers.amadeus.com/my-apps
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.amadeus.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.amadeus.com/terms-of-use-api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amadeus.com/en/policies/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://developers.amadeus.com/self-service/apis-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.amadeus.com/get-started/get-started-with-self-service-apis-335
- group: auth
  title: OAuth 2.0 Client Credentials
  type: Authentication
  url: https://developers.amadeus.com/self-service/apis-docs/guides/authorization-262
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.amadeus.com/self-service/apis-docs/guides/developer-guides/api-rate-limits/
- group: company
  title: ''
  type: Blog
  url: https://developers.amadeus.com/blog
- group: operate
  title: ''
  type: Support
  url: https://developers.amadeus.com/support
- group: operate
  title: ''
  type: FAQ
  url: https://developers.amadeus.com/self-service/apis-docs/guides/developer-guides/faq/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amadeus
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/cVrFBqx
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/amadeus4dev/amadeus-for-developers-s-public-workspace
- group: other
  title: ''
  type: TestData
  url: https://github.com/amadeus4dev/data-collection
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://www.npmjs.com/package/amadeus
- group: build
  title: Python SDK
  type: SDKs
  url: https://pypi.org/project/amadeus/
- group: build
  title: Java SDK
  type: SDKs
  url: https://central.sonatype.com/artifact/com.amadeus/amadeus-java
- group: build
  title: Ruby SDK
  type: SDKs
  url: https://github.com/amadeus4dev/amadeus-ruby
- group: build
  title: Self-Contained API Examples
  type: CodeExamples
  url: https://github.com/amadeus4dev/amadeus-code-examples
- group: build
  title: Flight Booking Demo (Python/Django)
  type: CodeExamples
  url: https://github.com/amadeus4dev/amadeus-flight-booking-django
- group: build
  title: Hotel Booking Demo (Python/Django)
  type: CodeExamples
  url: https://github.com/amadeus4dev/amadeus-hotel-booking-django
- group: build
  title: Hotel Search with Tours Demo
  type: CodeExamples
  url: https://github.com/amadeus4dev/amadeus-hotel-search-tours-django
- group: build
  title: Flight Price Analysis Demo
  type: CodeExamples
  url: https://github.com/amadeus4dev/amadeus-flight-price-analysis-django
- group: learn
  title: Developer Guides
  type: Tutorials
  url: https://github.com/amadeus4dev/developer-guides
- group: learn
  title: Hackathon Starter
  type: Tutorials
  url: https://github.com/amadeus4dev/hackathon-starter
- group: build
  title: MCP Server (Community - donghyun-chae)
  type: Tools
  url: https://github.com/donghyun-chae/mcp-amadeus
- group: build
  title: MCP Server (Community - PyPI mcp-amadeus)
  type: Tools
  url: https://pypi.org/project/mcp-amadeus/
- group: design
  href: https://artifacts.apis.io/amadeus/rules/amadeus-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amadeus-rules.yml
- group: design
  href: https://artifacts.apis.io/amadeus/vocabulary/amadeus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amadeus-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amadeus/json-ld/amadeus-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amadeus-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/amadeus/plans/amadeus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amadeus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amadeus/rate-limits/amadeus-rate-limits.yml
  title: API Commons Rate Limits
  type: RateLimits
  url: rate-limits/amadeus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amadeus/finops/amadeus-finops.yml
  title: ''
  type: FinOps
  url: finops/amadeus-finops.yml
- group: other
  href: https://artifacts.apis.io/amadeus/privacy/amadeus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amadeus-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/amadeusitgroup/ai-primitives-hub
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/amadeusitgroup/amadeus-travel-toolkit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/amadeusitgroup/PentestAssistant
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/amadeusitgroup/aidlc-studio
coverage:
  checked: '2026-12-07'
  detail: Developers portal pages return errors or require JavaScript rendering, preventing retrieval of OpenAPI specs.
  evidence:
  - status: error
    url: https://api.amadeus.com/openapi.json
  - status: error
    url: https://developers.amadeus.com/self-service/apis-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-05'
description: Amadeus for Developers was the self-service developer program from Amadeus IT Group, a technology provider for the global travel and tourism industry. Amadeus states on developers.amadeus.com that the self-service portal was decommissioned on July 17th and that the site now serves its Enterprise API Portal only, with over 100 Enterprise APIs, including SOAP services, available by request. The REST APIs listed here were published for the self-service program. Their test host, test.api.amadeus.com, no longer resolves and the OpenAPI repository is archived (both checked 2026-11-05).
examples:
- key_count: 5
  name: Airline Code Lookup Airline Example
  slug: airline-code-lookup-airline-example
- key_count: 2
  name: Airline Code Lookup Meta Example
  slug: airline-code-lookup-meta-example
- key_count: 4
  name: Airline Code Lookup Warning Example
  slug: airline-code-lookup-warning-example
- key_count: 8
  name: Airline Routes Locations Example
  slug: airline-routes-locations-example
- key_count: 2
  name: Airline Routes Meta Example
  slug: airline-routes-meta-example
- key_count: 3
  name: Airline Routes Response Airline Routes Example
  slug: airline-routes-response-airline-routes-example
- key_count: 1
  name: Airline Routes Response Error Example
  slug: airline-routes-response-error-example
- key_count: 4
  name: Airline Routes Warnings Example
  slug: airline-routes-warnings-example
- key_count: 6
  name: Airport City Search Address Example
  slug: airport-city-search-address-example
- key_count: 1
  name: Airport City Search Analytics Example
  slug: airport-city-search-analytics-example
- key_count: 2
  name: Airport City Search Collection Meta Example
  slug: airport-city-search-collection-meta-example
- key_count: 2
  name: Airport City Search Distance Example
  slug: airport-city-search-distance-example
- key_count: 1
  name: Airport City Search Error 400 Example
  slug: airport-city-search-error-400-example
- key_count: 1
  name: Airport City Search Error 404 Example
  slug: airport-city-search-error-404-example
- key_count: 1
  name: Airport City Search Error 500 Example
  slug: airport-city-search-error-500-example
- key_count: 2
  name: Airport City Search Geo Code Example
  slug: airport-city-search-geo-code-example
- key_count: 5
  name: Airport City Search Issue Example
  slug: airport-city-search-issue-example
- key_count: 1
  name: Airport City Search Links Example
  slug: airport-city-search-links-example
- key_count: 16
  name: Airport City Search Location Example
  slug: airport-city-search-location-example
- key_count: 1
  name: Airport City Search Travelers Example
  slug: airport-city-search-travelers-example
- key_count: 6
  name: Airport Nearest Relevant Address Example
  slug: airport-nearest-relevant-address-example
- key_count: 2
  name: Airport Nearest Relevant Analytics Example
  slug: airport-nearest-relevant-analytics-example
- key_count: 2
  name: Airport Nearest Relevant Collection Meta Example
  slug: airport-nearest-relevant-collection-meta-example
- key_count: 2
  name: Airport Nearest Relevant Distance Example
  slug: airport-nearest-relevant-distance-example
- key_count: 1
  name: Airport Nearest Relevant Error 400 Example
  slug: airport-nearest-relevant-error-400-example
- key_count: 1
  name: Airport Nearest Relevant Error 500 Example
  slug: airport-nearest-relevant-error-500-example
- key_count: 1
  name: Airport Nearest Relevant Flights Example
  slug: airport-nearest-relevant-flights-example
- key_count: 2
  name: Airport Nearest Relevant Geo Code Example
  slug: airport-nearest-relevant-geo-code-example
- key_count: 5
  name: Airport Nearest Relevant Issue Example
  slug: airport-nearest-relevant-issue-example
- key_count: 11
  name: Airport Nearest Relevant Location Example
  slug: airport-nearest-relevant-location-example
- key_count: 1
  name: Airport Nearest Relevant Travelers Example
  slug: airport-nearest-relevant-travelers-example
- key_count: 1
  name: Airport On Time Performance Error 400 Example
  slug: airport-on-time-performance-error-400-example
- key_count: 1
  name: Airport On Time Performance Error 500 Example
  slug: airport-on-time-performance-error-500-example
- key_count: 5
  name: Airport On Time Performance Issue Example
  slug: airport-on-time-performance-issue-example
- key_count: 3
  name: Airport On Time Performance Links Example
  slug: airport-on-time-performance-links-example
- key_count: 1
  name: Airport On Time Performance Meta Example
  slug: airport-on-time-performance-meta-example
- key_count: 5
  name: Airport On Time Performance On Time Prediction Example
  slug: airport-on-time-performance-on-time-prediction-example
- key_count: 2
  name: Airport On Time Performance Prediction Example
  slug: airport-on-time-performance-prediction-example
- key_count: 8
  name: Airport Routes Locations Example
  slug: airport-routes-locations-example
- key_count: 2
  name: Airport Routes Meta Example
  slug: airport-routes-meta-example
- key_count: 3
  name: Airport Routes Response Airport Routes Example
  slug: airport-routes-response-airport-routes-example
- key_count: 1
  name: Airport Routes Response Error Example
  slug: airport-routes-response-error-example
- key_count: 4
  name: Airport Routes Warnings Example
  slug: airport-routes-warnings-example
- key_count: 9
  name: Authorization Amadeus Oauth2 Token Example
  slug: authorization-amadeus-oauth2-token-example
- key_count: 1
  name: Branded Fares Upsell Aircraft Equipment Example
  slug: branded-fares-upsell-aircraft-equipment-example
- key_count: 2
  name: Branded Fares Upsell Allotment Details Example
  slug: branded-fares-upsell-allotment-details-example
- key_count: 3
  name: Branded Fares Upsell Baggage Allowance Example
  slug: branded-fares-upsell-baggage-allowance-example
- key_count: 2
  name: Branded Fares Upsell Chargeable Seat Example
  slug: branded-fares-upsell-chargeable-seat-example
- key_count: 3
  name: Branded Fares Upsell Co2 Emission Example
  slug: branded-fares-upsell-co2-emission-example
- key_count: 2
  name: Branded Fares Upsell Collection Meta Upsell Example
  slug: branded-fares-upsell-collection-meta-upsell-example
- key_count: 0
  name: Branded Fares Upsell Dictionaries Example
  slug: branded-fares-upsell-dictionaries-example
- key_count: 1
  name: Branded Fares Upsell Error 400 Example
  slug: branded-fares-upsell-error-400-example
- key_count: 1
  name: Branded Fares Upsell Error 500 Example
  slug: branded-fares-upsell-error-500-example
- key_count: 0
  name: Branded Fares Upsell Extended Price Example
  slug: branded-fares-upsell-extended-price-example
- key_count: 2
  name: Branded Fares Upsell Fee Example
  slug: branded-fares-upsell-fee-example
- key_count: 16
  name: Branded Fares Upsell Flight Offer Example
  slug: branded-fares-upsell-flight-offer-example
- key_count: 3
  name: Branded Fares Upsell Flight Offer Upsell In Example
  slug: branded-fares-upsell-flight-offer-upsell-in-example
- key_count: 6
  name: Branded Fares Upsell Flight Segment Example
  slug: branded-fares-upsell-flight-segment-example
- key_count: 5
  name: Branded Fares Upsell Issue Example
  slug: branded-fares-upsell-issue-example
- key_count: 2
  name: Branded Fares Upsell Location Value Example
  slug: branded-fares-upsell-location-value-example
- key_count: 1
  name: Branded Fares Upsell Operating Flight Example
  slug: branded-fares-upsell-operating-flight-example
- key_count: 2
  name: Branded Fares Upsell Original Flight End Point Example
  slug: branded-fares-upsell-original-flight-end-point-example
- key_count: 2
  name: Branded Fares Upsell Original Flight Stop Example
  slug: branded-fares-upsell-original-flight-stop-example
- key_count: 3
  name: Branded Fares Upsell Payment Example
  slug: branded-fares-upsell-payment-example
- key_count: 6
  name: Branded Fares Upsell Price Example
  slug: branded-fares-upsell-price-example
- key_count: 2
  name: Branded Fares Upsell Tax Example
  slug: branded-fares-upsell-tax-example
- key_count: 2
  name: City Search Meta Example
  slug: city-search-meta-example
- key_count: 4
  name: City Search Response City Search Example
  slug: city-search-response-city-search-example
- key_count: 1
  name: City Search Response Error Example
  slug: city-search-response-error-example
- key_count: 4
  name: City Search Warning Example
  slug: city-search-warning-example
- key_count: 1
  name: Flight Availabilities Search Aircraft Equipment Example
  slug: flight-availabilities-search-aircraft-equipment-example
- key_count: 2
  name: Flight Availabilities Search Allotment Details Example
  slug: flight-availabilities-search-allotment-details-example
- key_count: 3
  name: Flight Availabilities Search Availability Class Example
  slug: flight-availabilities-search-availability-class-example
- key_count: 2
  name: Flight Availabilities Search Cabin Restriction Example
  slug: flight-availabilities-search-cabin-restriction-example
- key_count: 3
  name: Flight Availabilities Search Carrier Restrictions Example
  slug: flight-availabilities-search-carrier-restrictions-example
- key_count: 3
  name: Flight Availabilities Search Co2 Emission Example
  slug: flight-availabilities-search-co2-emission-example
- key_count: 1
  name: Flight Availabilities Search Collection Meta Avail Search Example
  slug: flight-availabilities-search-collection-meta-avail-search-example
- key_count: 3
  name: Flight Availabilities Search Connection Restriction Example
  slug: flight-availabilities-search-connection-restriction-example
- key_count: 2
  name: Flight Availabilities Search Date Time Type Example
  slug: flight-availabilities-search-date-time-type-example
- key_count: 0
  name: Flight Availabilities Search Dictionaries Example
  slug: flight-availabilities-search-dictionaries-example
- key_count: 1
  name: Flight Availabilities Search Error 400 Example
  slug: flight-availabilities-search-error-400-example
- key_count: 1
  name: Flight Availabilities Search Error 500 Example
  slug: flight-availabilities-search-error-500-example
- key_count: 8
  name: Flight Availabilities Search Flight Availability Example
  slug: flight-availabilities-search-flight-availability-example
- key_count: 3
  name: Flight Availabilities Search Flight Filters Light Example
  slug: flight-availabilities-search-flight-filters-light-example
- key_count: 6
  name: Flight Availabilities Search Flight Segment Example
  slug: flight-availabilities-search-flight-segment-example
- key_count: 3
  name: Flight Availabilities Search Get Flight Availabilities Query Example
  slug: flight-availabilities-search-get-flight-availabilities-query-example
- key_count: 5
  name: Flight Availabilities Search Issue Example
  slug: flight-availabilities-search-issue-example
- key_count: 2
  name: Flight Availabilities Search Location Value Example
  slug: flight-availabilities-search-location-value-example
- key_count: 1
  name: Flight Availabilities Search Operating Flight Example
  slug: flight-availabilities-search-operating-flight-example
- key_count: 5
  name: Flight Availabilities Search Origin Destination Light Example
  slug: flight-availabilities-search-origin-destination-light-example
- key_count: 2
  name: Flight Availabilities Search Original Flight End Point Example
  slug: flight-availabilities-search-original-flight-end-point-example
- key_count: 2
  name: Flight Availabilities Search Original Flight Stop Example
  slug: flight-availabilities-search-original-flight-stop-example
- key_count: 2
  name: Flight Availabilities Search Search Criteria Light Example
  slug: flight-availabilities-search-search-criteria-light-example
- key_count: 3
  name: Flight Availabilities Search Traveler Info Example
  slug: flight-availabilities-search-traveler-info-example
- key_count: 3
  name: Flight Busiest Traveling Period Air Traffic Example
  slug: flight-busiest-traveling-period-air-traffic-example
- key_count: 1
  name: Flight Busiest Traveling Period Analytics Example
  slug: flight-busiest-traveling-period-analytics-example
- key_count: 2
  name: Flight Busiest Traveling Period Collection Meta Example
  slug: flight-busiest-traveling-period-collection-meta-example
- key_count: 1
  name: Flight Busiest Traveling Period Error 400 Example
  slug: flight-busiest-traveling-period-error-400-example
- key_count: 1
  name: Flight Busiest Traveling Period Error 500 Example
  slug: flight-busiest-traveling-period-error-500-example
- key_count: 5
  name: Flight Busiest Traveling Period Issue Example
  slug: flight-busiest-traveling-period-issue-example
- key_count: 1
  name: Flight Busiest Traveling Period Travelers Example
  slug: flight-busiest-traveling-period-travelers-example
- key_count: 5
  name: Flight Cheapest Date Search Defaults Example
  slug: flight-cheapest-date-search-defaults-example
- key_count: 0
  name: Flight Cheapest Date Search Dictionaries Example
  slug: flight-cheapest-date-search-dictionaries-example
- key_count: 1
  name: Flight Cheapest Date Search Error 400 Example
  slug: flight-cheapest-date-search-error-400-example
- key_count: 1
  name: Flight Cheapest Date Search Error 404 Example
  slug: flight-cheapest-date-search-error-404-example
- key_count: 1
  name: Flight Cheapest Date Search Error 500 Example
  slug: flight-cheapest-date-search-error-500-example
- key_count: 7
  name: Flight Cheapest Date Search Flight Date Example
  slug: flight-cheapest-date-search-flight-date-example
- key_count: 4
  name: Flight Cheapest Date Search Flight Dates Example
  slug: flight-cheapest-date-search-flight-dates-example
- key_count: 5
  name: Flight Cheapest Date Search Issue Example
  slug: flight-cheapest-date-search-issue-example
- key_count: 1
  name: Flight Cheapest Date Search Links Example
  slug: flight-cheapest-date-search-links-example
- key_count: 2
  name: Flight Cheapest Date Search Location Value Example
  slug: flight-cheapest-date-search-location-value-example
- key_count: 3
  name: Flight Cheapest Date Search Meta Example
  slug: flight-cheapest-date-search-meta-example
- key_count: 1
  name: Flight Cheapest Date Search Price Example
  slug: flight-cheapest-date-search-price-example
- key_count: 5
  name: Flight Checkin Links Checkin Link Example
  slug: flight-checkin-links-checkin-link-example
- key_count: 2
  name: Flight Checkin Links Collection Meta Example
  slug: flight-checkin-links-collection-meta-example
- key_count: 1
  name: Flight Checkin Links Error 400 Example
  slug: flight-checkin-links-error-400-example
- key_count: 1
  name: Flight Checkin Links Error 500 Example
  slug: flight-checkin-links-error-500-example
- key_count: 5
  name: Flight Checkin Links Issue Example
  slug: flight-checkin-links-issue-example
- key_count: 3
  name: Flight Checkin Links Parameter Example
  slug: flight-checkin-links-parameter-example
- key_count: 2
  name: Flight Choice Prediction Aircraft Equipment Example
  slug: flight-choice-prediction-aircraft-equipment-example
- key_count: 3
  name: Flight Choice Prediction Baggage Allowance Example
  slug: flight-choice-prediction-baggage-allowance-example
- key_count: 3
  name: Flight Choice Prediction Co2 Emission Example
  slug: flight-choice-prediction-co2-emission-example
- key_count: 1
  name: Flight Choice Prediction Collection Links Example
  slug: flight-choice-prediction-collection-links-example
- key_count: 3
  name: Flight Choice Prediction Collection Meta Example
  slug: flight-choice-prediction-collection-meta-example
- key_count: 0
  name: Flight Choice Prediction Dictionaries Example
  slug: flight-choice-prediction-dictionaries-example
- key_count: 1
  name: Flight Choice Prediction Error 400 Example
  slug: flight-choice-prediction-error-400-example
- key_count: 1
  name: Flight Choice Prediction Error 500 Example
  slug: flight-choice-prediction-error-500-example
- key_count: 0
  name: Flight Choice Prediction Extended Price Example
  slug: flight-choice-prediction-extended-price-example
- key_count: 2
  name: Flight Choice Prediction Fare Rules Example
  slug: flight-choice-prediction-fare-rules-example
- key_count: 2
  name: Flight Choice Prediction Fee Example
  slug: flight-choice-prediction-fee-example
- key_count: 17
  name: Flight Choice Prediction Flight Offer Example
  slug: flight-choice-prediction-flight-offer-example
- key_count: 3
  name: Flight Choice Prediction Flight Offers Search Reply Example
  slug: flight-choice-prediction-flight-offers-search-reply-example
- key_count: 9
  name: Flight Choice Prediction Flight Segment Example
  slug: flight-choice-prediction-flight-segment-example
- key_count: 5
  name: Flight Choice Prediction Issue Example
  slug: flight-choice-prediction-issue-example
- key_count: 2
  name: Flight Choice Prediction Location Value Example
  slug: flight-choice-prediction-location-value-example
- key_count: 3
  name: Flight Choice Prediction Operating Flight Example
  slug: flight-choice-prediction-operating-flight-example
- key_count: 2
  name: Flight Choice Prediction Original Flight End Point Example
  slug: flight-choice-prediction-original-flight-end-point-example
- key_count: 2
  name: Flight Choice Prediction Original Flight Stop Example
  slug: flight-choice-prediction-original-flight-stop-example
- key_count: 5
  name: Flight Choice Prediction Price Example
  slug: flight-choice-prediction-price-example
- key_count: 2
  name: Flight Choice Prediction Tax Example
  slug: flight-choice-prediction-tax-example
- key_count: 5
  name: Flight Choice Prediction Term And Condition Example
  slug: flight-choice-prediction-term-and-condition-example
- key_count: 6
  name: Flight Create Orders Address Example
  slug: flight-create-orders-address-example
- key_count: 3
  name: Flight Create Orders Air Travel Document Common Example
  slug: flight-create-orders-air-travel-document-common-example
- key_count: 1
  name: Flight Create Orders Aircraft Equipment Example
  slug: flight-create-orders-aircraft-equipment-example
- key_count: 6
  name: Flight Create Orders Airline Remark Example
  slug: flight-create-orders-airline-remark-example
- key_count: 2
  name: Flight Create Orders Allotment Details Example
  slug: flight-create-orders-allotment-details-example
- key_count: 3
  name: Flight Create Orders Associated Record Common Example
  slug: flight-create-orders-associated-record-common-example
- key_count: 3
  name: Flight Create Orders Automated Process Common Example
  slug: flight-create-orders-automated-process-common-example
- key_count: 5
  name: Flight Create Orders B2B Wallet Example
  slug: flight-create-orders-b2b-wallet-example
- key_count: 3
  name: Flight Create Orders Baggage Allowance Example
  slug: flight-create-orders-baggage-allowance-example
- key_count: 3
  name: Flight Create Orders Base Name Example
  slug: flight-create-orders-base-name-example
- key_count: 2
  name: Flight Create Orders Chargeable Seat Example
  slug: flight-create-orders-chargeable-seat-example
- key_count: 3
  name: Flight Create Orders Co2 Emission Example
  slug: flight-create-orders-co2-emission-example
- key_count: 2
  name: Flight Create Orders Collection Meta Link Example
  slug: flight-create-orders-collection-meta-link-example
- key_count: 3
  name: Flight Create Orders Contact Dictionary Example
  slug: flight-create-orders-contact-dictionary-example
- key_count: 4
  name: Flight Create Orders Credit Card Common Example
  slug: flight-create-orders-credit-card-common-example
- key_count: 0
  name: Flight Create Orders Credit Card Example
  slug: flight-create-orders-credit-card-example
- key_count: 0
  name: Flight Create Orders Dictionaries Example
  slug: flight-create-orders-dictionaries-example
- key_count: 5
  name: Flight Create Orders Discount Example
  slug: flight-create-orders-discount-example
- key_count: 7
  name: Flight Create Orders Document Example
  slug: flight-create-orders-document-example
- key_count: 2
  name: Flight Create Orders Elementary Price Example
  slug: flight-create-orders-elementary-price-example
- key_count: 4
  name: Flight Create Orders Emergency Contact Example
  slug: flight-create-orders-emergency-contact-example
- key_count: 1
  name: Flight Create Orders Error 400 Example
  slug: flight-create-orders-error-400-example
- key_count: 1
  name: Flight Create Orders Error 500 Example
  slug: flight-create-orders-error-500-example
- key_count: 0
  name: Flight Create Orders Extended Price Example
  slug: flight-create-orders-extended-price-example
- key_count: 2
  name: Flight Create Orders Fee Example
  slug: flight-create-orders-fee-example
- key_count: 16
  name: Flight Create Orders Flight Offer Example
  slug: flight-create-orders-flight-offer-example
- key_count: 14
  name: Flight Create Orders Flight Order Example
  slug: flight-create-orders-flight-order-example
- key_count: 6
  name: Flight Create Orders Flight Segment Example
  slug: flight-create-orders-flight-segment-example
- key_count: 5
  name: Flight Create Orders Form Of Identification Example
  slug: flight-create-orders-form-of-identification-example
- key_count: 3
  name: Flight Create Orders Form Of Payment Example
  slug: flight-create-orders-form-of-payment-example
- key_count: 5
  name: Flight Create Orders General Remark Example
  slug: flight-create-orders-general-remark-example
- key_count: 5
  name: Flight Create Orders Issue Example
  slug: flight-create-orders-issue-example
- key_count: 2
  name: Flight Create Orders Location Value Example
  slug: flight-create-orders-location-value-example
- key_count: 2
  name: Flight Create Orders Loyalty Program Example
  slug: flight-create-orders-loyalty-program-example
- key_count: 1
  name: Flight Create Orders Operating Flight Example
  slug: flight-create-orders-operating-flight-example
- key_count: 2
  name: Flight Create Orders Original Flight End Point Example
  slug: flight-create-orders-original-flight-end-point-example
- key_count: 2
  name: Flight Create Orders Original Flight Stop Example
  slug: flight-create-orders-original-flight-stop-example
- key_count: 2
  name: Flight Create Orders Other Method Example
  slug: flight-create-orders-other-method-example
- key_count: 3
  name: Flight Create Orders Phone Example
  slug: flight-create-orders-phone-example
- key_count: 6
  name: Flight Create Orders Price Example
  slug: flight-create-orders-price-example
- key_count: 2
  name: Flight Create Orders Remarks Example
  slug: flight-create-orders-remarks-example
- key_count: 4
  name: Flight Create Orders Stakeholder Example
  slug: flight-create-orders-stakeholder-example
- key_count: 2
  name: Flight Create Orders Tax Example
  slug: flight-create-orders-tax-example
- key_count: 4
  name: Flight Create Orders Ticketing Agreement Example
  slug: flight-create-orders-ticketing-agreement-example
- key_count: 2
  name: Flight Delay Prediction Collection Meta Link Example
  slug: flight-delay-prediction-collection-meta-link-example
- key_count: 5
  name: Flight Delay Prediction Delay Prediction Example
  slug: flight-delay-prediction-delay-prediction-example
- key_count: 1
  name: Flight Delay Prediction Error 400 Example
  slug: flight-delay-prediction-error-400-example
- key_count: 1
  name: Flight Delay Prediction Error 500 Example
  slug: flight-delay-prediction-error-500-example
- key_count: 5
  name: Flight Delay Prediction Issue Example
  slug: flight-delay-prediction-issue-example
- key_count: 2
  name: Flight Delay Prediction Prediction Example
  slug: flight-delay-prediction-prediction-example
- key_count: 5
  name: Flight Inspiration Search Defaults Example
  slug: flight-inspiration-search-defaults-example
- key_count: 0
  name: Flight Inspiration Search Dictionaries Example
  slug: flight-inspiration-search-dictionaries-example
- key_count: 1
  name: Flight Inspiration Search Error 400 Example
  slug: flight-inspiration-search-error-400-example
- key_count: 1
  name: Flight Inspiration Search Error 404 Example
  slug: flight-inspiration-search-error-404-example
- key_count: 1
  name: Flight Inspiration Search Error 500 Example
  slug: flight-inspiration-search-error-500-example
- key_count: 7
  name: Flight Inspiration Search Flight Destination Example
  slug: flight-inspiration-search-flight-destination-example
- key_count: 3
  name: Flight Inspiration Search Flight Destinations Example
  slug: flight-inspiration-search-flight-destinations-example
- key_count: 5
  name: Flight Inspiration Search Issue Example
  slug: flight-inspiration-search-issue-example
- key_count: 1
  name: Flight Inspiration Search Links Example
  slug: flight-inspiration-search-links-example
- key_count: 2
  name: Flight Inspiration Search Location Value Example
  slug: flight-inspiration-search-location-value-example
- key_count: 3
  name: Flight Inspiration Search Meta Example
  slug: flight-inspiration-search-meta-example
- key_count: 1
  name: Flight Inspiration Search Price Example
  slug: flight-inspiration-search-price-example
- key_count: 4
  name: Flight Most Booked Destinations Air Traffic Example
  slug: flight-most-booked-destinations-air-traffic-example
- key_count: 2
  name: Flight Most Booked Destinations Analytics Example
  slug: flight-most-booked-destinations-analytics-example
- key_count: 2
  name: Flight Most Booked Destinations Collection Meta Example
  slug: flight-most-booked-destinations-collection-meta-example
- key_count: 1
  name: Flight Most Booked Destinations Error 400 Example
  slug: flight-most-booked-destinations-error-400-example
- key_count: 1
  name: Flight Most Booked Destinations Error 500 Example
  slug: flight-most-booked-destinations-error-500-example
- key_count: 1
  name: Flight Most Booked Destinations Flights Example
  slug: flight-most-booked-destinations-flights-example
- key_count: 5
  name: Flight Most Booked Destinations Issue Example
  slug: flight-most-booked-destinations-issue-example
- key_count: 1
  name: Flight Most Booked Destinations Travelers Example
  slug: flight-most-booked-destinations-travelers-example
- key_count: 4
  name: Flight Most Traveled Destinations Air Traffic Example
  slug: flight-most-traveled-destinations-air-traffic-example
- key_count: 2
  name: Flight Most Traveled Destinations Analytics Example
  slug: flight-most-traveled-destinations-analytics-example
- key_count: 2
  name: Flight Most Traveled Destinations Collection Meta Example
  slug: flight-most-traveled-destinations-collection-meta-example
- key_count: 1
  name: Flight Most Traveled Destinations Error 400 Example
  slug: flight-most-traveled-destinations-error-400-example
- key_count: 1
  name: Flight Most Traveled Destinations Error 500 Example
  slug: flight-most-traveled-destinations-error-500-example
- key_count: 1
  name: Flight Most Traveled Destinations Flights Example
  slug: flight-most-traveled-destinations-flights-example
- key_count: 5
  name: Flight Most Traveled Destinations Issue Example
  slug: flight-most-traveled-destinations-issue-example
- key_count: 1
  name: Flight Most Traveled Destinations Travelers Example
  slug: flight-most-traveled-destinations-travelers-example
- key_count: 6
  name: Flight Offers Price Address Example
  slug: flight-offers-price-address-example
- key_count: 1
  name: Flight Offers Price Aircraft Equipment Example
  slug: flight-offers-price-aircraft-equipment-example
- key_count: 2
  name: Flight Offers Price Allotment Details Example
  slug: flight-offers-price-allotment-details-example
- key_count: 3
  name: Flight Offers Price Baggage Allowance Example
  slug: flight-offers-price-baggage-allowance-example
- key_count: 3
  name: Flight Offers Price Base Name Example
  slug: flight-offers-price-base-name-example
- key_count: 2
  name: Flight Offers Price Chargeable Seat Example
  slug: flight-offers-price-chargeable-seat-example
- key_count: 3
  name: Flight Offers Price Co2 Emission Example
  slug: flight-offers-price-co2-emission-example
- key_count: 3
  name: Flight Offers Price Contact Dictionary Example
  slug: flight-offers-price-contact-dictionary-example
- key_count: 4
  name: Flight Offers Price Credit Card Fee Example
  slug: flight-offers-price-credit-card-fee-example
- key_count: 4
  name: Flight Offers Price Detailed Fare Rules Example
  slug: flight-offers-price-detailed-fare-rules-example
- key_count: 0
  name: Flight Offers Price Dictionaries Example
  slug: flight-offers-price-dictionaries-example
- key_count: 5
  name: Flight Offers Price Discount Example
  slug: flight-offers-price-discount-example
- key_count: 7
  name: Flight Offers Price Document Example
  slug: flight-offers-price-document-example
- key_count: 2
  name: Flight Offers Price Elementary Price Example
  slug: flight-offers-price-elementary-price-example
- key_count: 4
  name: Flight Offers Price Emergency Contact Example
  slug: flight-offers-price-emergency-contact-example
- key_count: 1
  name: Flight Offers Price Error 400 Example
  slug: flight-offers-price-error-400-example
- key_count: 1
  name: Flight Offers Price Error 500 Example
  slug: flight-offers-price-error-500-example
- key_count: 0
  name: Flight Offers Price Extended Price Example
  slug: flight-offers-price-extended-price-example
- key_count: 2
  name: Flight Offers Price Fare Rules Example
  slug: flight-offers-price-fare-rules-example
- key_count: 2
  name: Flight Offers Price Fee Example
  slug: flight-offers-price-fee-example
- key_count: 16
  name: Flight Offers Price Flight Offer Example
  slug: flight-offers-price-flight-offer-example
- key_count: 4
  name: Flight Offers Price Flight Offer Pricing In Example
  slug: flight-offers-price-flight-offer-pricing-in-example
- key_count: 3
  name: Flight Offers Price Flight Offer Pricing Out Example
  slug: flight-offers-price-flight-offer-pricing-out-example
- key_count: 6
  name: Flight Offers Price Flight Segment Example
  slug: flight-offers-price-flight-segment-example
- key_count: 5
  name: Flight Offers Price Issue Example
  slug: flight-offers-price-issue-example
- key_count: 2
  name: Flight Offers Price Location Value Example
  slug: flight-offers-price-location-value-example
- key_count: 2
  name: Flight Offers Price Loyalty Program Example
  slug: flight-offers-price-loyalty-program-example
- key_count: 1
  name: Flight Offers Price Operating Flight Example
  slug: flight-offers-price-operating-flight-example
- key_count: 2
  name: Flight Offers Price Original Flight End Point Example
  slug: flight-offers-price-original-flight-end-point-example
- key_count: 2
  name: Flight Offers Price Original Flight Stop Example
  slug: flight-offers-price-original-flight-stop-example
- key_count: 6
  name: Flight Offers Price Other Services Example
  slug: flight-offers-price-other-services-example
- key_count: 3
  name: Flight Offers Price Phone Example
  slug: flight-offers-price-phone-example
- key_count: 6
  name: Flight Offers Price Price Example
  slug: flight-offers-price-price-example
- key_count: 4
  name: Flight Offers Price Stakeholder Example
  slug: flight-offers-price-stakeholder-example
- key_count: 2
  name: Flight Offers Price Tax Example
  slug: flight-offers-price-tax-example
- key_count: 5
  name: Flight Offers Price Term And Condition Example
  slug: flight-offers-price-term-and-condition-example
- key_count: 1
  name: Flight Offers Search Aircraft Equipment Example
  slug: flight-offers-search-aircraft-equipment-example
- key_count: 2
  name: Flight Offers Search Allotment Details Example
  slug: flight-offers-search-allotment-details-example
- key_count: 3
  name: Flight Offers Search Baggage Allowance Example
  slug: flight-offers-search-baggage-allowance-example
- key_count: 2
  name: Flight Offers Search Cabin Restriction Example
  slug: flight-offers-search-cabin-restriction-example
- key_count: 3
  name: Flight Offers Search Carrier Restrictions Example
  slug: flight-offers-search-carrier-restrictions-example
- key_count: 2
  name: Flight Offers Search Chargeable Seat Example
  slug: flight-offers-search-chargeable-seat-example
- key_count: 3
  name: Flight Offers Search Co2 Emission Example
  slug: flight-offers-search-co2-emission-example
- key_count: 2
  name: Flight Offers Search Collection Meta Example
  slug: flight-offers-search-collection-meta-example
- key_count: 2
  name: Flight Offers Search Collection Meta Link Example
  slug: flight-offers-search-collection-meta-link-example
- key_count: 4
  name: Flight Offers Search Connection Restriction Example
  slug: flight-offers-search-connection-restriction-example
- key_count: 2
  name: Flight Offers Search Date Time Type Example
  slug: flight-offers-search-date-time-type-example
- key_count: 0
  name: Flight Offers Search Dictionaries Example
  slug: flight-offers-search-dictionaries-example
- key_count: 1
  name: Flight Offers Search Error 400 Example
  slug: flight-offers-search-error-400-example
- key_count: 1
  name: Flight Offers Search Error 500 Example
  slug: flight-offers-search-error-500-example
- key_count: 0
  name: Flight Offers Search Extended Price Example
  slug: flight-offers-search-extended-price-example
- key_count: 4
  name: Flight Offers Search Extended Pricing Options Example
  slug: flight-offers-search-extended-pricing-options-example
- key_count: 2
  name: Flight Offers Search Fee Example
  slug: flight-offers-search-fee-example
- key_count: 9
  name: Flight Offers Search Flight Filters Example
  slug: flight-offers-search-flight-filters-example
- key_count: 16
  name: Flight Offers Search Flight Offer Example
  slug: flight-offers-search-flight-offer-example
- key_count: 6
  name: Flight Offers Search Flight Segment Example
  slug: flight-offers-search-flight-segment-example
- key_count: 5
  name: Flight Offers Search Get Flight Offers Query Example
  slug: flight-offers-search-get-flight-offers-query-example
- key_count: 5
  name: Flight Offers Search Issue Example
  slug: flight-offers-search-issue-example
- key_count: 2
  name: Flight Offers Search Location Value Example
  slug: flight-offers-search-location-value-example
- key_count: 1
  name: Flight Offers Search Operating Flight Example
  slug: flight-offers-search-operating-flight-example
- key_count: 5
  name: Flight Offers Search Origin Destination Light Example
  slug: flight-offers-search-origin-destination-light-example
- key_count: 2
  name: Flight Offers Search Original Flight End Point Example
  slug: flight-offers-search-original-flight-end-point-example
- key_count: 2
  name: Flight Offers Search Original Flight Stop Example
  slug: flight-offers-search-original-flight-stop-example
- key_count: 6
  name: Flight Offers Search Price Example
  slug: flight-offers-search-price-example
- key_count: 9
  name: Flight Offers Search Search Criteria Example
  slug: flight-offers-search-search-criteria-example
- key_count: 2
  name: Flight Offers Search Tax Example
  slug: flight-offers-search-tax-example
- key_count: 3
  name: Flight Offers Search Traveler Info Example
  slug: flight-offers-search-traveler-info-example
- key_count: 6
  name: Flight Order Management Address Example
  slug: flight-order-management-address-example
- key_count: 3
  name: Flight Order Management Air Travel Document Common Example
  slug: flight-order-management-air-travel-document-common-example
- key_count: 1
  name: Flight Order Management Aircraft Equipment Example
  slug: flight-order-management-aircraft-equipment-example
- key_count: 6
  name: Flight Order Management Airline Remark Example
  slug: flight-order-management-airline-remark-example
- key_count: 2
  name: Flight Order Management Allotment Details Example
  slug: flight-order-management-allotment-details-example
- key_count: 3
  name: Flight Order Management Associated Record Common Example
  slug: flight-order-management-associated-record-common-example
- key_count: 3
  name: Flight Order Management Automated Process Common Example
  slug: flight-order-management-automated-process-common-example
- key_count: 5
  name: Flight Order Management B2B Wallet Example
  slug: flight-order-management-b2b-wallet-example
- key_count: 3
  name: Flight Order Management Baggage Allowance Example
  slug: flight-order-management-baggage-allowance-example
- key_count: 3
  name: Flight Order Management Base Name Example
  slug: flight-order-management-base-name-example
- key_count: 2
  name: Flight Order Management Chargeable Seat Example
  slug: flight-order-management-chargeable-seat-example
- key_count: 3
  name: Flight Order Management Co2 Emission Example
  slug: flight-order-management-co2-emission-example
- key_count: 2
  name: Flight Order Management Collection Meta Link Example
  slug: flight-order-management-collection-meta-link-example
- key_count: 3
  name: Flight Order Management Contact Dictionary Example
  slug: flight-order-management-contact-dictionary-example
- key_count: 4
  name: Flight Order Management Credit Card Common Example
  slug: flight-order-management-credit-card-common-example
- key_count: 0
  name: Flight Order Management Credit Card Example
  slug: flight-order-management-credit-card-example
- key_count: 0
  name: Flight Order Management Dictionaries Example
  slug: flight-order-management-dictionaries-example
- key_count: 5
  name: Flight Order Management Discount Example
  slug: flight-order-management-discount-example
- key_count: 7
  name: Flight Order Management Document Example
  slug: flight-order-management-document-example
- key_count: 2
  name: Flight Order Management Elementary Price Example
  slug: flight-order-management-elementary-price-example
- key_count: 4
  name: Flight Order Management Emergency Contact Example
  slug: flight-order-management-emergency-contact-example
- key_count: 1
  name: Flight Order Management Error 400 Example
  slug: flight-order-management-error-400-example
- key_count: 1
  name: Flight Order Management Error 404 Example
  slug: flight-order-management-error-404-example
- key_count: 1
  name: Flight Order Management Error 500 Example
  slug: flight-order-management-error-500-example
- key_count: 0
  name: Flight Order Management Extended Price Example
  slug: flight-order-management-extended-price-example
- key_count: 2
  name: Flight Order Management Fee Example
  slug: flight-order-management-fee-example
- key_count: 16
  name: Flight Order Management Flight Offer Example
  slug: flight-order-management-flight-offer-example
- key_count: 14
  name: Flight Order Management Flight Order Example
  slug: flight-order-management-flight-order-example
- key_count: 9
  name: Flight Order Management Flight Segment Example
  slug: flight-order-management-flight-segment-example
- key_count: 5
  name: Flight Order Management Form Of Identification Example
  slug: flight-order-management-form-of-identification-example
- key_count: 3
  name: Flight Order Management Form Of Payment Example
  slug: flight-order-management-form-of-payment-example
- key_count: 5
  name: Flight Order Management General Remark Example
  slug: flight-order-management-general-remark-example
- key_count: 5
  name: Flight Order Management Issue Example
  slug: flight-order-management-issue-example
- key_count: 2
  name: Flight Order Management Location Value Example
  slug: flight-order-management-location-value-example
- key_count: 2
  name: Flight Order Management Loyalty Program Example
  slug: flight-order-management-loyalty-program-example
- key_count: 1
  name: Flight Order Management Operating Flight Example
  slug: flight-order-management-operating-flight-example
- key_count: 2
  name: Flight Order Management Original Flight End Point Example
  slug: flight-order-management-original-flight-end-point-example
- key_count: 2
  name: Flight Order Management Original Flight Stop Example
  slug: flight-order-management-original-flight-stop-example
- key_count: 2
  name: Flight Order Management Other Method Example
  slug: flight-order-management-other-method-example
- key_count: 3
  name: Flight Order Management Phone Example
  slug: flight-order-management-phone-example
- key_count: 6
  name: Flight Order Management Price Example
  slug: flight-order-management-price-example
- key_count: 2
  name: Flight Order Management Remarks Example
  slug: flight-order-management-remarks-example
- key_count: 4
  name: Flight Order Management Stakeholder Example
  slug: flight-order-management-stakeholder-example
- key_count: 2
  name: Flight Order Management Tax Example
  slug: flight-order-management-tax-example
- key_count: 4
  name: Flight Order Management Ticketing Agreement Example
  slug: flight-order-management-ticketing-agreement-example
- key_count: 1
  name: Flight Price Analysis Error 400 Example
  slug: flight-price-analysis-error-400-example
- key_count: 1
  name: Flight Price Analysis Error 500 Example
  slug: flight-price-analysis-error-500-example
- key_count: 8
  name: Flight Price Analysis Itinerary Price Metric Example
  slug: flight-price-analysis-itinerary-price-metric-example
- key_count: 4
  name: Flight Price Analysis Warning Example
  slug: flight-price-analysis-warning-example
- key_count: 5
  name: Hotel Booking Address Example
  slug: hotel-booking-address-example
- key_count: 4
  name: Hotel Booking Arrival Flight Details Example
  slug: hotel-booking-arrival-flight-details-example
- key_count: 4
  name: Hotel Booking Create Hotel Booking Example
  slug: hotel-booking-create-hotel-booking-example
- key_count: 7
  name: Hotel Booking Guest Example
  slug: hotel-booking-guest-example
- key_count: 2
  name: Hotel Booking Guests Example
  slug: hotel-booking-guests-example
- key_count: 9
  name: Hotel Booking Hotel Booking Example
  slug: hotel-booking-hotel-booking-example
- key_count: 3
  name: Hotel Booking Hotel Contact Example
  slug: hotel-booking-hotel-contact-example
- key_count: 6
  name: Hotel Booking Hotel Order Example
  slug: hotel-booking-hotel-order-example
- key_count: 4
  name: Hotel Booking Hotel Product Deposit Policy Example
  slug: hotel-booking-hotel-product-deposit-policy-example
- key_count: 11
  name: Hotel Booking Hotel Product Example
  slug: hotel-booking-hotel-product-example
- key_count: 2
  name: Hotel Booking Hotel Product Payment Policy Example
  slug: hotel-booking-hotel-product-payment-policy-example
- key_count: 3
  name: Hotel Booking Payment Input Example
  slug: hotel-booking-payment-input-example
- key_count: 5
  name: Hotel Booking Payment Output Example
  slug: hotel-booking-payment-output-example
- key_count: 5
  name: Hotel Booking Price Example
  slug: hotel-booking-price-example
- key_count: 2
  name: Hotel Booking Qualified Free Text Example
  slug: hotel-booking-qualified-free-text-example
- key_count: 3
  name: Hotel Booking Room Association Example
  slug: hotel-booking-room-association-example
- key_count: 2
  name: Hotel Booking V1 Associated Record Example
  slug: hotel-booking-v1-associated-record-example
- key_count: 2
  name: Hotel Booking V1 Contact Example
  slug: hotel-booking-v1-contact-example
- key_count: 5
  name: Hotel Booking V1 Hotel Booking Light Example
  slug: hotel-booking-v1-hotel-booking-light-example
- key_count: 3
  name: Hotel Booking V1 Name Example
  slug: hotel-booking-v1-name-example
- key_count: 3
  name: Hotel Booking V1 Payment Example
  slug: hotel-booking-v1-payment-example
- key_count: 3
  name: Hotel Booking V1 Stakeholder Example
  slug: hotel-booking-v1-stakeholder-example
- key_count: 3
  name: Hotel Booking V1 Warning Example
  slug: hotel-booking-v1-warning-example
- key_count: 7
  name: Hotel Booking Warning Example
  slug: hotel-booking-warning-example
- key_count: 1
  name: Hotel List Error 400 Example
  slug: hotel-list-error-400-example
- key_count: 1
  name: Hotel List Error 404 Example
  slug: hotel-list-error-404-example
- key_count: 1
  name: Hotel List Error 500 Example
  slug: hotel-list-error-500-example
- key_count: 2
  name: Hotel List Hotel Search Response Example
  slug: hotel-list-hotel-search-response-example
- key_count: 3
  name: Hotel List Meta Example
  slug: hotel-list-meta-example
- key_count: 1
  name: Hotel Ratings Collection Links Example
  slug: hotel-ratings-collection-links-example
- key_count: 2
  name: Hotel Ratings Collection Meta Example
  slug: hotel-ratings-collection-meta-example
- key_count: 3
  name: Hotel Ratings Error Source Example
  slug: hotel-ratings-error-source-example
- key_count: 1
  name: Hotel Ratings Error400 Example
  slug: hotel-ratings-error400-example
- key_count: 1
  name: Hotel Ratings Error401 Example
  slug: hotel-ratings-error401-example
- key_count: 1
  name: Hotel Ratings Error500 Example
  slug: hotel-ratings-error500-example
- key_count: 6
  name: Hotel Ratings Hotel Sentiment Example
  slug: hotel-ratings-hotel-sentiment-example
- key_count: 5
  name: Hotel Ratings Warning Example
  slug: hotel-ratings-warning-example
- key_count: 3
  name: Hotel Search Error Source Example
  slug: hotel-search-error-source-example
- key_count: 6
  name: Hotel Search Hotel Example
  slug: hotel-search-hotel-example
- key_count: 16
  name: Hotel Search Hotel Offer Example
  slug: hotel-search-hotel-offer-example
- key_count: 5
  name: Hotel Search Hotel Offers Example
  slug: hotel-search-hotel-offers-example
- key_count: 6
  name: Hotel Search Hotel Product Cancellation Policy Example
  slug: hotel-search-hotel-product-cancellation-policy-example
- key_count: 4
  name: Hotel Search Hotel Product Check In Out Policy Example
  slug: hotel-search-hotel-product-check-in-out-policy-example
- key_count: 3
  name: Hotel Search Hotel Product Commission Example
  slug: hotel-search-hotel-product-commission-example
- key_count: 4
  name: Hotel Search Hotel Product Deposit Policy Example
  slug: hotel-search-hotel-product-deposit-policy-example
- key_count: 3
  name: Hotel Search Hotel Product Estimated Room Type Example
  slug: hotel-search-hotel-product-estimated-room-type-example
- key_count: 2
  name: Hotel Search Hotel Product Guarantee Policy Example
  slug: hotel-search-hotel-product-guarantee-policy-example
- key_count: 2
  name: Hotel Search Hotel Product Guests Example
  slug: hotel-search-hotel-product-guests-example
- key_count: 1
  name: Hotel Search Hotel Product Hold Policy Example
  slug: hotel-search-hotel-product-hold-policy-example
- key_count: 7
  name: Hotel Search Hotel Product Hotel Price Example
  slug: hotel-search-hotel-product-hotel-price-example
- key_count: 2
  name: Hotel Search Hotel Product Payment Policy Example
  slug: hotel-search-hotel-product-payment-policy-example
- key_count: 7
  name: Hotel Search Hotel Product Policy Details Example
  slug: hotel-search-hotel-product-policy-details-example
- key_count: 7
  name: Hotel Search Hotel Product Price Variation Example
  slug: hotel-search-hotel-product-price-variation-example
- key_count: 2
  name: Hotel Search Hotel Product Price Variations Example
  slug: hotel-search-hotel-product-price-variations-example
- key_count: 2
  name: Hotel Search Hotel Product Rate Family Example
  slug: hotel-search-hotel-product-rate-family-example
- key_count: 3
  name: Hotel Search Hotel Product Room Details Example
  slug: hotel-search-hotel-product-room-details-example
- key_count: 1
  name: Hotel Search Markup Example
  slug: hotel-search-markup-example
- key_count: 1
  name: Hotel Search Multi Response Example
  slug: hotel-search-multi-response-example
- key_count: 5
  name: Hotel Search Price Example
  slug: hotel-search-price-example
- key_count: 2
  name: Hotel Search Pricing Response Example
  slug: hotel-search-pricing-response-example
- key_count: 2
  name: Hotel Search Qualified Free Text Example
  slug: hotel-search-qualified-free-text-example
- key_count: 8
  name: Hotel Search Tax Example
  slug: hotel-search-tax-example
- key_count: 2
  name: Location Score Meta Example
  slug: location-score-meta-example
- key_count: 1
  name: Location Score Response Error Example
  slug: location-score-response-error-example
- key_count: 3
  name: Location Score Response Location Score Example
  slug: location-score-response-location-score-example
- key_count: 4
  name: Location Score Warning Example
  slug: location-score-warning-example
- key_count: 1
  name: On Demand Flight Status Aircraft Equipment Example
  slug: on-demand-flight-status-aircraft-equipment-example
- key_count: 3
  name: On Demand Flight Status Arrival Example
  slug: on-demand-flight-status-arrival-example
- key_count: 2
  name: On Demand Flight Status Collection Meta Example
  slug: on-demand-flight-status-collection-meta-example
- key_count: 6
  name: On Demand Flight Status Dated Flight Example
  slug: on-demand-flight-status-dated-flight-example
- key_count: 1
  name: On Demand Flight Status Delay Example
  slug: on-demand-flight-status-delay-example
- key_count: 3
  name: On Demand Flight Status Departure Example
  slug: on-demand-flight-status-departure-example
- key_count: 1
  name: On Demand Flight Status Error 400 Example
  slug: on-demand-flight-status-error-400-example
- key_count: 1
  name: On Demand Flight Status Error 401 Example
  slug: on-demand-flight-status-error-401-example
- key_count: 1
  name: On Demand Flight Status Error 500 Example
  slug: on-demand-flight-status-error-500-example
- key_count: 3
  name: On Demand Flight Status Flight Designator Example
  slug: on-demand-flight-status-flight-designator-example
- key_count: 3
  name: On Demand Flight Status Flight Point Example
  slug: on-demand-flight-status-flight-point-example
- key_count: 1
  name: On Demand Flight Status Gate Example
  slug: on-demand-flight-status-gate-example
- key_count: 5
  name: On Demand Flight Status Issue Example
  slug: on-demand-flight-status-issue-example
- key_count: 4
  name: On Demand Flight Status Leg Example
  slug: on-demand-flight-status-leg-example
- key_count: 1
  name: On Demand Flight Status Partnership Example
  slug: on-demand-flight-status-partnership-example
- key_count: 4
  name: On Demand Flight Status Segment Example
  slug: on-demand-flight-status-segment-example
- key_count: 1
  name: On Demand Flight Status Terminal Example
  slug: on-demand-flight-status-terminal-example
- key_count: 3
  name: On Demand Flight Status Timing Example
  slug: on-demand-flight-status-timing-example
- key_count: 2
  name: Points Of Interest Collection Meta Example
  slug: points-of-interest-collection-meta-example
- key_count: 1
  name: Points Of Interest Error 400 Example
  slug: points-of-interest-error-400-example
- key_count: 1
  name: Points Of Interest Error 404 Example
  slug: points-of-interest-error-404-example
- key_count: 1
  name: Points Of Interest Error 500 Example
  slug: points-of-interest-error-500-example
- key_count: 2
  name: Points Of Interest Geo Code Example
  slug: points-of-interest-geo-code-example
- key_count: 5
  name: Points Of Interest Issue Example
  slug: points-of-interest-issue-example
- key_count: 1
  name: Points Of Interest Links Example
  slug: points-of-interest-links-example
- key_count: 9
  name: Points Of Interest Location Example
  slug: points-of-interest-location-example
- key_count: 2
  name: Safe Place Collection Meta Example
  slug: safe-place-collection-meta-example
- key_count: 1
  name: Safe Place Error 400 Example
  slug: safe-place-error-400-example
- key_count: 1
  name: Safe Place Error 404 Example
  slug: safe-place-error-404-example
- key_count: 1
  name: Safe Place Error 500 Example
  slug: safe-place-error-500-example
- key_count: 2
  name: Safe Place Geo Code Example
  slug: safe-place-geo-code-example
- key_count: 5
  name: Safe Place Issue Example
  slug: safe-place-issue-example
- key_count: 1
  name: Safe Place Links Example
  slug: safe-place-links-example
- key_count: 6
  name: Safe Place Location Example
  slug: safe-place-location-example
- key_count: 0
  name: Safe Place Safety Rated Location Example
  slug: safe-place-safety-rated-location-example
- key_count: 7
  name: Safe Place Safety Score Example
  slug: safe-place-safety-score-example
- key_count: 9
  name: Seatmap Display Address Example
  slug: seatmap-display-address-example
- key_count: 2
  name: Seatmap Display Aircraft Cabin Amenities Example
  slug: seatmap-display-aircraft-cabin-amenities-example
- key_count: 1
  name: Seatmap Display Aircraft Equipment Example
  slug: seatmap-display-aircraft-equipment-example
- key_count: 1
  name: Seatmap Display Amenity Example
  slug: seatmap-display-amenity-example
- key_count: 4
  name: Seatmap Display Amenity Media Example
  slug: seatmap-display-amenity-media-example
- key_count: 5
  name: Seatmap Display Amenity Seat Example
  slug: seatmap-display-amenity-seat-example
- key_count: 2
  name: Seatmap Display Available Seats Counter Example
  slug: seatmap-display-available-seats-counter-example
- key_count: 4
  name: Seatmap Display Baggage Allowance Example
  slug: seatmap-display-baggage-allowance-example
- key_count: 3
  name: Seatmap Display Base Name Example
  slug: seatmap-display-base-name-example
- key_count: 3
  name: Seatmap Display Co2 Emission Example
  slug: seatmap-display-co2-emission-example
- key_count: 2
  name: Seatmap Display Collection Meta Example
  slug: seatmap-display-collection-meta-example
- key_count: 2
  name: Seatmap Display Contact Dictionary Example
  slug: seatmap-display-contact-dictionary-example
- key_count: 2
  name: Seatmap Display Coordinates Example
  slug: seatmap-display-coordinates-example
- key_count: 9
  name: Seatmap Display Deck Configuration Example
  slug: seatmap-display-deck-configuration-example
- key_count: 4
  name: Seatmap Display Deck Example
  slug: seatmap-display-deck-example
- key_count: 5
  name: Seatmap Display Discount Example
  slug: seatmap-display-discount-example
- key_count: 7
  name: Seatmap Display Document Example
  slug: seatmap-display-document-example
- key_count: 2
  name: Seatmap Display Elementary Price Example
  slug: seatmap-display-elementary-price-example
- key_count: 4
  name: Seatmap Display Emergency Contact Example
  slug: seatmap-display-emergency-contact-example
- key_count: 1
  name: Seatmap Display Error 400 Example
  slug: seatmap-display-error-400-example
- key_count: 1
  name: Seatmap Display Error 404 Example
  slug: seatmap-display-error-404-example
- key_count: 1
  name: Seatmap Display Error 500 Example
  slug: seatmap-display-error-500-example
- key_count: 0
  name: Seatmap Display Extended Price Example
  slug: seatmap-display-extended-price-example
- key_count: 0
  name: Seatmap Display Facility Dictionary Example
  slug: seatmap-display-facility-dictionary-example
- key_count: 5
  name: Seatmap Display Facility Example
  slug: seatmap-display-facility-example
- key_count: 2
  name: Seatmap Display Fare Rules Example
  slug: seatmap-display-fare-rules-example
- key_count: 2
  name: Seatmap Display Fee Example
  slug: seatmap-display-fee-example
- key_count: 3
  name: Seatmap Display Flight End Point Example
  slug: seatmap-display-flight-end-point-example
- key_count: 16
  name: Seatmap Display Flight Offer Example
  slug: seatmap-display-flight-offer-example
- key_count: 8
  name: Seatmap Display Flight Segment Example
  slug: seatmap-display-flight-segment-example
- key_count: 5
  name: Seatmap Display Flight Stop Example
  slug: seatmap-display-flight-stop-example
- key_count: 5
  name: Seatmap Display Issue Example
  slug: seatmap-display-issue-example
- key_count: 1
  name: Seatmap Display Link Example
  slug: seatmap-display-link-example
- key_count: 2
  name: Seatmap Display Location Value Example
  slug: seatmap-display-location-value-example
- key_count: 2
  name: Seatmap Display Loyalty Program Example
  slug: seatmap-display-loyalty-program-example
- key_count: 3
  name: Seatmap Display Operating Flight Example
  slug: seatmap-display-operating-flight-example
- key_count: 9
  name: Seatmap Display Phone Example
  slug: seatmap-display-phone-example
- key_count: 5
  name: Seatmap Display Price Example
  slug: seatmap-display-price-example
- key_count: 2
  name: Seatmap Display Qualified Free Text Example
  slug: seatmap-display-qualified-free-text-example
- key_count: 0
  name: Seatmap Display Seat Characteristic Dictionary Example
  slug: seatmap-display-seat-characteristic-dictionary-example
- key_count: 5
  name: Seatmap Display Seat Example
  slug: seatmap-display-seat-example
- key_count: 15
  name: Seatmap Display Seat Map Example
  slug: seatmap-display-seat-map-example
- key_count: 3
  name: Seatmap Display Seatmap Traveler Pricing Example
  slug: seatmap-display-seatmap-traveler-pricing-example
- key_count: 4
  name: Seatmap Display Stakeholder Example
  slug: seatmap-display-stakeholder-example
- key_count: 2
  name: Seatmap Display Tax Example
  slug: seatmap-display-tax-example
- key_count: 5
  name: Seatmap Display Term And Condition Example
  slug: seatmap-display-term-and-condition-example
- key_count: 12
  name: Tours And Activities Activity Example
  slug: tours-and-activities-activity-example
- key_count: 2
  name: Tours And Activities Collection Meta Example
  slug: tours-and-activities-collection-meta-example
- key_count: 2
  name: Tours And Activities Elementary Price Example
  slug: tours-and-activities-elementary-price-example
- key_count: 1
  name: Tours And Activities Error 400 Example
  slug: tours-and-activities-error-400-example
- key_count: 1
  name: Tours And Activities Error 404 Example
  slug: tours-and-activities-error-404-example
- key_count: 1
  name: Tours And Activities Error 500 Example
  slug: tours-and-activities-error-500-example
- key_count: 2
  name: Tours And Activities Geo Code Example
  slug: tours-and-activities-geo-code-example
- key_count: 5
  name: Tours And Activities Issue Example
  slug: tours-and-activities-issue-example
- key_count: 1
  name: Tours And Activities Link Example
  slug: tours-and-activities-link-example
- key_count: 5
  name: Transfer Book Address Common Example
  slug: transfer-book-address-common-example
- key_count: 7
  name: Transfer Book Address Example
  slug: transfer-book-address-example
- key_count: 1
  name: Transfer Book Agency Example
  slug: transfer-book-agency-example
- key_count: 2
  name: Transfer Book Baggage Example
  slug: transfer-book-baggage-example
- key_count: 7
  name: Transfer Book Cancellation Rule Example
  slug: transfer-book-cancellation-rule-example
- key_count: 2
  name: Transfer Book Contact Example
  slug: transfer-book-contact-example
- key_count: 2
  name: Transfer Book Corporation Example
  slug: transfer-book-corporation-example
- key_count: 5
  name: Transfer Book Credit Card Example
  slug: transfer-book-credit-card-example
- key_count: 2
  name: Transfer Book Discount Code Example
  slug: transfer-book-discount-code-example
- key_count: 2
  name: Transfer Book Distance Example
  slug: transfer-book-distance-example
- key_count: 6
  name: Transfer Book Equipment Example
  slug: transfer-book-equipment-example
- key_count: 1
  name: Transfer Book Error 400 Example
  slug: transfer-book-error-400-example
- key_count: 1
  name: Transfer Book Error 401 Example
  slug: transfer-book-error-401-example
- key_count: 1
  name: Transfer Book Error 500 Example
  slug: transfer-book-error-500-example
- key_count: 8
  name: Transfer Book Extra Service Example
  slug: transfer-book-extra-service-example
- key_count: 5
  name: Transfer Book Issue Example
  slug: transfer-book-issue-example
- key_count: 6
  name: Transfer Book Location Example
  slug: transfer-book-location-example
- key_count: 2
  name: Transfer Book Loyalty Number Example
  slug: transfer-book-loyalty-number-example
- key_count: 4
  name: Transfer Book Name Example
  slug: transfer-book-name-example
- key_count: 1
  name: Transfer Book Partner Info Example
  slug: transfer-book-partner-info-example
- key_count: 2
  name: Transfer Book Passenger Characteristics Example
  slug: transfer-book-passenger-characteristics-example
- key_count: 4
  name: Transfer Book Payment Example
  slug: transfer-book-payment-example
- key_count: 1
  name: Transfer Book Points And Cash Example
  slug: transfer-book-points-and-cash-example
- key_count: 3
  name: Transfer Book Seat Example
  slug: transfer-book-seat-example
- key_count: 7
  name: Transfer Book Service Provider Example
  slug: transfer-book-service-provider-example
- key_count: 3
  name: Transfer Book Stop Over Example
  slug: transfer-book-stop-over-example
- key_count: 15
  name: Transfer Book Transfer Example
  slug: transfer-book-transfer-example
- key_count: 6
  name: Transfer Book Transfer Order Example
  slug: transfer-book-transfer-order-example
- key_count: 4
  name: Transfer Book Travel Segment Example
  slug: transfer-book-travel-segment-example
- key_count: 3
  name: Transfer Book Travel Segment Location Example
  slug: transfer-book-travel-segment-location-example
- key_count: 6
  name: Transfer Book Vehicle Example
  slug: transfer-book-vehicle-example
- key_count: 1
  name: Transfer Management Error 400 Example
  slug: transfer-management-error-400-example
- key_count: 1
  name: Transfer Management Error 401 Example
  slug: transfer-management-error-401-example
- key_count: 1
  name: Transfer Management Error 404 Example
  slug: transfer-management-error-404-example
- key_count: 1
  name: Transfer Management Error 500 Example
  slug: transfer-management-error-500-example
- key_count: 5
  name: Transfer Management Issue Example
  slug: transfer-management-issue-example
- key_count: 2
  name: Transfer Management Transfer Cancellation Example
  slug: transfer-management-transfer-cancellation-example
- key_count: 5
  name: Transfer Search Address Common Example
  slug: transfer-search-address-common-example
- key_count: 7
  name: Transfer Search Address Example
  slug: transfer-search-address-example
- key_count: 2
  name: Transfer Search Baggage Example
  slug: transfer-search-baggage-example
- key_count: 7
  name: Transfer Search Cancellation Rule Example
  slug: transfer-search-cancellation-rule-example
- key_count: 2
  name: Transfer Search Contact Example
  slug: transfer-search-contact-example
- key_count: 2
  name: Transfer Search Discount Code Example
  slug: transfer-search-discount-code-example
- key_count: 2
  name: Transfer Search Distance Example
  slug: transfer-search-distance-example
- key_count: 6
  name: Transfer Search Equipment Example
  slug: transfer-search-equipment-example
- key_count: 1
  name: Transfer Search Error 400 Example
  slug: transfer-search-error-400-example
- key_count: 1
  name: Transfer Search Error 401 Example
  slug: transfer-search-error-401-example
- key_count: 1
  name: Transfer Search Error 500 Example
  slug: transfer-search-error-500-example
- key_count: 8
  name: Transfer Search Extra Service Example
  slug: transfer-search-extra-service-example
- key_count: 5
  name: Transfer Search Issue Example
  slug: transfer-search-issue-example
- key_count: 6
  name: Transfer Search Location Example
  slug: transfer-search-location-example
- key_count: 1
  name: Transfer Search Partner Info Example
  slug: transfer-search-partner-info-example
- key_count: 2
  name: Transfer Search Passenger Characteristics Example
  slug: transfer-search-passenger-characteristics-example
- key_count: 1
  name: Transfer Search Points And Cash Example
  slug: transfer-search-points-and-cash-example
- key_count: 3
  name: Transfer Search Seat Example
  slug: transfer-search-seat-example
- key_count: 7
  name: Transfer Search Service Provider Example
  slug: transfer-search-service-provider-example
- key_count: 3
  name: Transfer Search Stop Over Example
  slug: transfer-search-stop-over-example
- key_count: 12
  name: Transfer Search Stop Over Request Example
  slug: transfer-search-stop-over-request-example
- key_count: 4
  name: Transfer Search Travel Segment Example
  slug: transfer-search-travel-segment-example
- key_count: 3
  name: Transfer Search Travel Segment Location Example
  slug: transfer-search-travel-segment-location-example
- key_count: 6
  name: Transfer Search Vehicle Example
  slug: transfer-search-vehicle-example
- key_count: 2
  name: Travel Recommendations Meta Example
  slug: travel-recommendations-meta-example
- key_count: 1
  name: Travel Recommendations Response Error Example
  slug: travel-recommendations-response-error-example
- key_count: 3
  name: Travel Recommendations Response Recommended Location Example
  slug: travel-recommendations-response-recommended-location-example
- key_count: 4
  name: Travel Recommendations Warning Example
  slug: travel-recommendations-warning-example
- key_count: 1
  name: Trip Purpose Prediction Defaults Example
  slug: trip-purpose-prediction-defaults-example
- key_count: 1
  name: Trip Purpose Prediction Error 400 Example
  slug: trip-purpose-prediction-error-400-example
- key_count: 1
  name: Trip Purpose Prediction Error 500 Example
  slug: trip-purpose-prediction-error-500-example
- key_count: 5
  name: Trip Purpose Prediction Issue Example
  slug: trip-purpose-prediction-issue-example
- key_count: 3
  name: Trip Purpose Prediction Links Example
  slug: trip-purpose-prediction-links-example
- key_count: 2
  name: Trip Purpose Prediction Meta Example
  slug: trip-purpose-prediction-meta-example
- key_count: 2
  name: Trip Purpose Prediction Prediction Example
  slug: trip-purpose-prediction-prediction-example
- key_count: 5
  name: Trip Purpose Prediction Purpose Prediction Example
  slug: trip-purpose-prediction-purpose-prediction-example
features:
- description: Comprehensive catalog spanning flights, hotels, destination experiences, cars and transfers, market insights, itinerary management, and AI-powered prediction.
  name: 40+ Travel REST APIs
- description: Server-to-server authentication with short-lived bearer tokens (~30 min TTL) on a single token endpoint shared by all APIs.
  name: OAuth 2.0 Client Credentials
- description: Free, cached test environment for development; production environment for live data with pay-as-you-go billing above monthly free tiers.
  name: Test and Production Environments
- description: Official SDKs for Node.js, Python, Java, and Ruby with built-in token management, retries, and pagination.
  name: Multi-Language SDKs
- description: Trip Purpose, Flight Choice, Flight Delay, Price Analysis, Travel Recommendations, and Location Score APIs powered by machine learning over Amadeus travel data.
  name: AI-Powered Predictions
- description: Hotel ratings derived from millions of online reviews, broken down by service, room, location, and food.
  name: Sentiment-Analyzed Hotel Ratings
- description: Branded Fares Upsell and SeatMap Display surface merchandising opportunities at search and booking time.
  name: Branded Fares and Ancillaries
- description: Most booked destinations, most traveled destinations, and busiest travel periods power demand and trend analytics.
  name: Market Insights APIs
- description: Curated Postman collection with examples for every Self-Service API, maintained by the amadeus4dev team.
  name: Postman Public Workspace
- description: Canonical Swagger/OpenAPI specs published on GitHub at amadeus4dev/amadeus-open-api-specification.
  name: Open OpenAPI Specifications Repository
finops:
- has_sources: true
  method: derived
  name: Amadeus Finops
  primary_unit: ''
  service_category: ''
  slug: amadeus-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amadeus.png
integrations:
- description: Official Amadeus for Developers public workspace with collections for every Self-Service API.
  name: Postman
- description: Official npm package `amadeus` with built-in OAuth handling.
  name: Node.js
- description: Official PyPI package `amadeus` with built-in OAuth handling and pagination.
  name: Python
- description: Official Maven Central artifact `com.amadeus:amadeus-java`.
  name: Java
- description: Official Ruby SDK at github.com/amadeus4dev/amadeus-ruby.
  name: Ruby
- description: Multiple sample Django apps demonstrating flight booking, hotel booking, and tours integration.
  name: Django
- description: Several community MCP servers expose Amadeus Self-Service APIs as tools for Claude and other LLM agents.
  name: Model Context Protocol (MCP)
- description: Community example using the Bottleneck rate-limiter to manage Amadeus TPS quotas in Node.js apps.
  name: Bottleneck
json_schemas:
- name: Airline
  property_count: 5
  slug: airline-code-lookup-airline
- name: Meta
  property_count: 2
  slug: airline-code-lookup-meta
- name: Warning
  property_count: 4
  slug: airline-code-lookup-warning
- name: locations
  property_count: 8
  slug: airline-routes-locations
- name: meta
  property_count: 2
  slug: airline-routes-meta
- name: response_airlineRoutes
  property_count: 3
  slug: airline-routes-response-airline-routes
- name: response_error
  property_count: 1
  slug: airline-routes-response-error
- name: warnings
  property_count: 4
  slug: airline-routes-warnings
- name: Address
  property_count: 6
  slug: airport-city-search-address
- name: Analytics
  property_count: 1
  slug: airport-city-search-analytics
- name: Collection_Meta
  property_count: 2
  slug: airport-city-search-collection-meta
- name: Distance
  property_count: 2
  slug: airport-city-search-distance
- name: Error_400
  property_count: 1
  slug: airport-city-search-error-400
- name: Error_404
  property_count: 1
  slug: airport-city-search-error-404
- name: Error_500
  property_count: 1
  slug: airport-city-search-error-500
- name: GeoCode
  property_count: 2
  slug: airport-city-search-geo-code
- name: Issue
  property_count: 5
  slug: airport-city-search-issue
- name: Links
  property_count: 3
  slug: airport-city-search-links
- name: Location
  property_count: 16
  slug: airport-city-search-location
- name: Travelers
  property_count: 1
  slug: airport-city-search-travelers
- name: Address
  property_count: 6
  slug: airport-nearest-relevant-address
- name: Analytics
  property_count: 2
  slug: airport-nearest-relevant-analytics
- name: Collection_Meta
  property_count: 2
  slug: airport-nearest-relevant-collection-meta
- name: Distance
  property_count: 2
  slug: airport-nearest-relevant-distance
- name: Error_400
  property_count: 1
  slug: airport-nearest-relevant-error-400
- name: Error_500
  property_count: 1
  slug: airport-nearest-relevant-error-500
- name: Flights
  property_count: 1
  slug: airport-nearest-relevant-flights
- name: GeoCode
  property_count: 2
  slug: airport-nearest-relevant-geo-code
- name: Issue
  property_count: 5
  slug: airport-nearest-relevant-issue
- name: Location
  property_count: 11
  slug: airport-nearest-relevant-location
- name: Travelers
  property_count: 1
  slug: airport-nearest-relevant-travelers
- name: Error_400
  property_count: 1
  slug: airport-on-time-performance-error-400
- name: Error_500
  property_count: 1
  slug: airport-on-time-performance-error-500
- name: Issue
  property_count: 5
  slug: airport-on-time-performance-issue
- name: Links
  property_count: 3
  slug: airport-on-time-performance-links
- name: Meta
  property_count: 1
  slug: airport-on-time-performance-meta
- name: OnTimePrediction
  property_count: 5
  slug: airport-on-time-performance-on-time-prediction
- name: PredictionResultType
  property_count: 0
  slug: airport-on-time-performance-prediction-result-type
- name: Prediction
  property_count: 2
  slug: airport-on-time-performance-prediction
- name: locations
  property_count: 8
  slug: airport-routes-locations
- name: meta
  property_count: 2
  slug: airport-routes-meta
- name: response_airportRoutes
  property_count: 3
  slug: airport-routes-response-airport-routes
- name: response_error
  property_count: 1
  slug: airport-routes-response-error
- name: warnings
  property_count: 4
  slug: airport-routes-warnings
- name: Hotel
  property_count: 10
  slug: amadeus-media-hotel-list-hotel
- name: HotelSearchResponse
  property_count: 2
  slug: amadeus-media-hotel-list-hotel-search-response
- name: AmadeusOAuth2Token
  property_count: 9
  slug: authorization-amadeus-oauth2-token
- name: AdditionalServiceType
  property_count: 0
  slug: branded-fares-upsell-additional-service-type
- name: AircraftEntry
  property_count: 0
  slug: branded-fares-upsell-aircraft-entry
- name: AircraftEquipment
  property_count: 1
  slug: branded-fares-upsell-aircraft-equipment
- name: AllotmentDetails
  property_count: 2
  slug: branded-fares-upsell-allotment-details
- name: BaggageAllowance
  property_count: 3
  slug: branded-fares-upsell-baggage-allowance
- name: CarrierEntry
  property_count: 0
  slug: branded-fares-upsell-carrier-entry
- name: ChargeableCheckdBags
  property_count: 4
  slug: branded-fares-upsell-chargeable-checkd-bags
- name: ChargeableSeat
  property_count: 2
  slug: branded-fares-upsell-chargeable-seat
- name: Co2Emission
  property_count: 3
  slug: branded-fares-upsell-co2-emission
- name: Collection_Meta_Upsell
  property_count: 2
  slug: branded-fares-upsell-collection-meta-upsell
- name: CurrencyEntry
  property_count: 0
  slug: branded-fares-upsell-currency-entry
- name: Dictionaries
  property_count: 4
  slug: branded-fares-upsell-dictionaries
- name: Error_400
  property_count: 1
  slug: branded-fares-upsell-error-400
- name: Error_500
  property_count: 1
  slug: branded-fares-upsell-error-500
- name: Extended_Price
  property_count: 10
  slug: branded-fares-upsell-extended-price
- name: Fee
  property_count: 2
  slug: branded-fares-upsell-fee
- name: FeeType
  property_count: 0
  slug: branded-fares-upsell-fee-type
- name: FlightEndPoint
  property_count: 3
  slug: branded-fares-upsell-flight-end-point
- name: FlightOffer
  property_count: 16
  slug: branded-fares-upsell-flight-offer
- name: FlightOfferSource
  property_count: 0
  slug: branded-fares-upsell-flight-offer-source
- name: FlightOfferUpsellIn
  property_count: 3
  slug: branded-fares-upsell-flight-offer-upsell-in
- name: FlightSegment
  property_count: 8
  slug: branded-fares-upsell-flight-segment
- name: FlightStop
  property_count: 4
  slug: branded-fares-upsell-flight-stop
- name: Issue
  property_count: 5
  slug: branded-fares-upsell-issue
- name: LocationEntry
  property_count: 0
  slug: branded-fares-upsell-location-entry
- name: LocationValue
  property_count: 2
  slug: branded-fares-upsell-location-value
- name: OperatingFlight
  property_count: 1
  slug: branded-fares-upsell-operating-flight
- name: OriginalFlightEndPoint
  property_count: 2
  slug: branded-fares-upsell-original-flight-end-point
- name: OriginalFlightStop
  property_count: 2
  slug: branded-fares-upsell-original-flight-stop
- name: PaymentBrand
  property_count: 0
  slug: branded-fares-upsell-payment-brand
- name: Payment
  property_count: 3
  slug: branded-fares-upsell-payment
- name: Price
  property_count: 6
  slug: branded-fares-upsell-price
- name: PricingOptionsFareType
  property_count: 0
  slug: branded-fares-upsell-pricing-options-fare-type
- name: Segment
  property_count: 12
  slug: branded-fares-upsell-segment
- name: ServiceName
  property_count: 0
  slug: branded-fares-upsell-service-name
- name: SliceDiceIndicator
  property_count: 0
  slug: branded-fares-upsell-slice-dice-indicator
- name: Tax
  property_count: 2
  slug: branded-fares-upsell-tax
- name: TravelClass
  property_count: 0
  slug: branded-fares-upsell-travel-class
- name: TravelerPricingFareOption
  property_count: 0
  slug: branded-fares-upsell-traveler-pricing-fare-option
- name: TravelerType
  property_count: 0
  slug: branded-fares-upsell-traveler-type
- name: Location
  property_count: 7
  slug: city-search-location
- name: Meta
  property_count: 2
  slug: city-search-meta
- name: response_citySearch
  property_count: 4
  slug: city-search-response-city-search
- name: response_error
  property_count: 1
  slug: city-search-response-error
- name: Warning
  property_count: 4
  slug: city-search-warning
- name: AircraftEntry
  property_count: 0
  slug: flight-availabilities-search-aircraft-entry
- name: AircraftEquipment
  property_count: 1
  slug: flight-availabilities-search-aircraft-equipment
- name: AllotmentDetails
  property_count: 2
  slug: flight-availabilities-search-allotment-details
- name: AvailabilityClass
  property_count: 4
  slug: flight-availabilities-search-availability-class
- name: CabinRestriction
  property_count: 2
  slug: flight-availabilities-search-cabin-restriction
- name: CarrierEntry
  property_count: 0
  slug: flight-availabilities-search-carrier-entry
- name: CarrierRestrictions
  property_count: 3
  slug: flight-availabilities-search-carrier-restrictions
- name: Co2Emission
  property_count: 3
  slug: flight-availabilities-search-co2-emission
- name: Collection_Meta_AvailSearch
  property_count: 1
  slug: flight-availabilities-search-collection-meta-avail-search
- name: ConnectionRestriction
  property_count: 3
  slug: flight-availabilities-search-connection-restriction
- name: CurrencyEntry
  property_count: 0
  slug: flight-availabilities-search-currency-entry
- name: DateTimeType
  property_count: 2
  slug: flight-availabilities-search-date-time-type
- name: Dictionaries
  property_count: 4
  slug: flight-availabilities-search-dictionaries
- name: Error_400
  property_count: 1
  slug: flight-availabilities-search-error-400
- name: Error_500
  property_count: 1
  slug: flight-availabilities-search-error-500
- name: Extended_OriginDestinationLight
  property_count: 7
  slug: flight-availabilities-search-extended-origin-destination-light
- name: Extended_SearchCriteria
  property_count: 4
  slug: flight-availabilities-search-extended-search-criteria
- name: Extended_Segment
  property_count: 14
  slug: flight-availabilities-search-extended-segment
- name: FlightAvailability
  property_count: 8
  slug: flight-availabilities-search-flight-availability
- name: FlightEndPoint
  property_count: 3
  slug: flight-availabilities-search-flight-end-point
- name: FlightFiltersLight
  property_count: 3
  slug: flight-availabilities-search-flight-filters-light
- name: FlightOfferSource
  property_count: 0
  slug: flight-availabilities-search-flight-offer-source
- name: FlightSegment
  property_count: 8
  slug: flight-availabilities-search-flight-segment
- name: FlightStop
  property_count: 4
  slug: flight-availabilities-search-flight-stop
- name: GetFlightAvailabilitiesQuery
  property_count: 4
  slug: flight-availabilities-search-get-flight-availabilities-query
- name: Issue
  property_count: 5
  slug: flight-availabilities-search-issue
- name: LocationEntry
  property_count: 0
  slug: flight-availabilities-search-location-entry
- name: LocationValue
  property_count: 2
  slug: flight-availabilities-search-location-value
- name: OperatingFlight
  property_count: 1
  slug: flight-availabilities-search-operating-flight
- name: OriginDestinationLight
  property_count: 5
  slug: flight-availabilities-search-origin-destination-light
- name: OriginalFlightEndPoint
  property_count: 2
  slug: flight-availabilities-search-original-flight-end-point
- name: OriginalFlightStop
  property_count: 2
  slug: flight-availabilities-search-original-flight-stop
- name: SearchCriteriaLight
  property_count: 2
  slug: flight-availabilities-search-search-criteria-light
- name: Segment
  property_count: 12
  slug: flight-availabilities-search-segment
- name: TourAllotment
  property_count: 4
  slug: flight-availabilities-search-tour-allotment
- name: TravelClass
  property_count: 0
  slug: flight-availabilities-search-travel-class
- name: TravelerInfo
  property_count: 3
  slug: flight-availabilities-search-traveler-info
- name: TravelerType
  property_count: 0
  slug: flight-availabilities-search-traveler-type
- name: Air_Traffic
  property_count: 3
  slug: flight-busiest-traveling-period-air-traffic
- name: Analytics
  property_count: 1
  slug: flight-busiest-traveling-period-analytics
- name: Collection_Meta
  property_count: 2
  slug: flight-busiest-traveling-period-collection-meta
- name: Error_400
  property_count: 1
  slug: flight-busiest-traveling-period-error-400
- name: Error_500
  property_count: 1
  slug: flight-busiest-traveling-period-error-500
- name: Issue
  property_count: 5
  slug: flight-busiest-traveling-period-issue
- name: Travelers
  property_count: 1
  slug: flight-busiest-traveling-period-travelers
- name: CurrencyDictionary
  property_count: 0
  slug: flight-cheapest-date-search-currency-dictionary
- name: Defaults
  property_count: 5
  slug: flight-cheapest-date-search-defaults
- name: Dictionaries
  property_count: 2
  slug: flight-cheapest-date-search-dictionaries
- name: Error_400
  property_count: 1
  slug: flight-cheapest-date-search-error-400
- name: Error_404
  property_count: 1
  slug: flight-cheapest-date-search-error-404
- name: Error_500
  property_count: 1
  slug: flight-cheapest-date-search-error-500
- name: FlightDate
  property_count: 7
  slug: flight-cheapest-date-search-flight-date
- name: FlightDates
  property_count: 4
  slug: flight-cheapest-date-search-flight-dates
- name: Issue
  property_count: 5
  slug: flight-cheapest-date-search-issue
- name: Links
  property_count: 1
  slug: flight-cheapest-date-search-links
- name: LocationDictionary
  property_count: 0
  slug: flight-cheapest-date-search-location-dictionary
- name: LocationValue
  property_count: 2
  slug: flight-cheapest-date-search-location-value
- name: Meta
  property_count: 3
  slug: flight-cheapest-date-search-meta
- name: Price
  property_count: 1
  slug: flight-cheapest-date-search-price
- name: CheckinLink
  property_count: 5
  slug: flight-checkin-links-checkin-link
- name: Collection_Meta
  property_count: 2
  slug: flight-checkin-links-collection-meta
- name: Error_400
  property_count: 1
  slug: flight-checkin-links-error-400
- name: Error_500
  property_count: 1
  slug: flight-checkin-links-error-500
- name: Issue
  property_count: 5
  slug: flight-checkin-links-issue
- name: Parameter
  property_count: 3
  slug: flight-checkin-links-parameter
- name: AdditionalServiceType
  property_count: 0
  slug: flight-choice-prediction-additional-service-type
- name: AircraftEntry
  property_count: 0
  slug: flight-choice-prediction-aircraft-entry
- name: AircraftEquipment
  property_count: 2
  slug: flight-choice-prediction-aircraft-equipment
- name: BaggageAllowance
  property_count: 3
  slug: flight-choice-prediction-baggage-allowance
- name: CarrierEntry
  property_count: 0
  slug: flight-choice-prediction-carrier-entry
- name: Co2Emission
  property_count: 3
  slug: flight-choice-prediction-co2-emission
- name: CollectionLinks
  property_count: 6
  slug: flight-choice-prediction-collection-links
- name: Collection_Meta
  property_count: 3
  slug: flight-choice-prediction-collection-meta
- name: CurrencyEntry
  property_count: 0
  slug: flight-choice-prediction-currency-entry
- name: Dictionaries
  property_count: 4
  slug: flight-choice-prediction-dictionaries
- name: Error_400
  property_count: 1
  slug: flight-choice-prediction-error-400
- name: Error_500
  property_count: 1
  slug: flight-choice-prediction-error-500
- name: Extended_Price
  property_count: 9
  slug: flight-choice-prediction-extended-price
- name: FareRules
  property_count: 2
  slug: flight-choice-prediction-fare-rules
- name: Fee
  property_count: 2
  slug: flight-choice-prediction-fee
- name: FeeType
  property_count: 0
  slug: flight-choice-prediction-fee-type
- name: FlightEndPoint
  property_count: 3
  slug: flight-choice-prediction-flight-end-point
- name: FlightOffer
  property_count: 17
  slug: flight-choice-prediction-flight-offer
- name: FlightOfferSource
  property_count: 0
  slug: flight-choice-prediction-flight-offer-source
- name: FlightOffersSearchReply
  property_count: 4
  slug: flight-choice-prediction-flight-offers-search-reply
- name: FlightSegment
  property_count: 11
  slug: flight-choice-prediction-flight-segment
- name: FlightStop
  property_count: 4
  slug: flight-choice-prediction-flight-stop
- name: Issue
  property_count: 5
  slug: flight-choice-prediction-issue
- name: LocationEntry
  property_count: 0
  slug: flight-choice-prediction-location-entry
- name: LocationValue
  property_count: 2
  slug: flight-choice-prediction-location-value
- name: OperatingFlight
  property_count: 3
  slug: flight-choice-prediction-operating-flight
- name: OriginalFlightEndPoint
  property_count: 2
  slug: flight-choice-prediction-original-flight-end-point
- name: OriginalFlightStop
  property_count: 2
  slug: flight-choice-prediction-original-flight-stop
- name: Price
  property_count: 5
  slug: flight-choice-prediction-price
- name: PricingOptionsFareType
  property_count: 0
  slug: flight-choice-prediction-pricing-options-fare-type
- name: Segment
  property_count: 15
  slug: flight-choice-prediction-segment
- name: ServiceName
  property_count: 0
  slug: flight-choice-prediction-service-name
- name: SliceDiceIndicator
  property_count: 0
  slug: flight-choice-prediction-slice-dice-indicator
- name: Tax
  property_count: 2
  slug: flight-choice-prediction-tax
- name: TermAndCondition
  property_count: 5
  slug: flight-choice-prediction-term-and-condition
- name: TravelClass
  property_count: 0
  slug: flight-choice-prediction-travel-class
- name: TravelerPricingFareOption
  property_count: 0
  slug: flight-choice-prediction-traveler-pricing-fare-option
- name: TravelerType
  property_count: 0
  slug: flight-choice-prediction-traveler-type
- name: AdditionalServiceType
  property_count: 0
  slug: flight-create-orders-additional-service-type
- name: Address
  property_count: 6
  slug: flight-create-orders-address
- name: AirTravelDocumentCommon
  property_count: 3
  slug: flight-create-orders-air-travel-document-common
- name: AirTravelDocument
  property_count: 5
  slug: flight-create-orders-air-travel-document
- name: AircraftEntry
  property_count: 0
  slug: flight-create-orders-aircraft-entry
- name: AircraftEquipment
  property_count: 1
  slug: flight-create-orders-aircraft-equipment
- name: AirlineRemark
  property_count: 6
  slug: flight-create-orders-airline-remark
- name: AirlineRemarkType
  property_count: 0
  slug: flight-create-orders-airline-remark-type
- name: AllotmentDetails
  property_count: 2
  slug: flight-create-orders-allotment-details
- name: AssociatedRecordCommon
  property_count: 3
  slug: flight-create-orders-associated-record-common
- name: AssociatedRecord
  property_count: 4
  slug: flight-create-orders-associated-record
- name: AutomatedProcessCode
  property_count: 0
  slug: flight-create-orders-automated-process-code
- name: AutomatedProcessCommon
  property_count: 3
  slug: flight-create-orders-automated-process-common
- name: AutomatedProcess
  property_count: 6
  slug: flight-create-orders-automated-process
- name: B2bWallet
  property_count: 6
  slug: flight-create-orders-b2b-wallet
- name: BaggageAllowance
  property_count: 3
  slug: flight-create-orders-baggage-allowance
- name: BaseName
  property_count: 3
  slug: flight-create-orders-base-name
- name: CarrierEntry
  property_count: 0
  slug: flight-create-orders-carrier-entry
- name: ChargeableCheckdBags
  property_count: 4
  slug: flight-create-orders-chargeable-checkd-bags
- name: ChargeableSeat
  property_count: 2
  slug: flight-create-orders-chargeable-seat
- name: Co2Emission
  property_count: 3
  slug: flight-create-orders-co2-emission
- name: Collection_Meta_Link
  property_count: 2
  slug: flight-create-orders-collection-meta-link
- name: ContactDictionary
  property_count: 4
  slug: flight-create-orders-contact-dictionary
- name: ContactPurpose
  property_count: 0
  slug: flight-create-orders-contact-purpose
- name: Contact
  property_count: 7
  slug: flight-create-orders-contact
- name: CreditCardBrand
  property_count: 0
  slug: flight-create-orders-credit-card-brand
- name: CreditCardCommon
  property_count: 4
  slug: flight-create-orders-credit-card-common
- name: CreditCard
  property_count: 6
  slug: flight-create-orders-credit-card
- name: CurrencyEntry
  property_count: 0
  slug: flight-create-orders-currency-entry
- name: Dictionaries
  property_count: 4
  slug: flight-create-orders-dictionaries
- name: Discount
  property_count: 5
  slug: flight-create-orders-discount
- name: DiscountTravelerType
  property_count: 0
  slug: flight-create-orders-discount-traveler-type
- name: DiscountType
  property_count: 0
  slug: flight-create-orders-discount-type
- name: Document
  property_count: 7
  slug: flight-create-orders-document
- name: DocumentType
  property_count: 0
  slug: flight-create-orders-document-type
- name: ElementaryPrice
  property_count: 2
  slug: flight-create-orders-elementary-price
- name: EmergencyContact
  property_count: 4
  slug: flight-create-orders-emergency-contact
- name: Error_400
  property_count: 1
  slug: flight-create-orders-error-400
- name: Error_500
  property_count: 1
  slug: flight-create-orders-error-500
- name: Extended_Price
  property_count: 10
  slug: flight-create-orders-extended-price
- name: Fee
  property_count: 2
  slug: flight-create-orders-fee
- name: FeeType
  property_count: 0
  slug: flight-create-orders-fee-type
- name: FlightEndPoint
  property_count: 3
  slug: flight-create-orders-flight-end-point
- name: FlightOffer
  property_count: 16
  slug: flight-create-orders-flight-offer
- name: FlightOfferSource
  property_count: 0
  slug: flight-create-orders-flight-offer-source
- name: FlightOrder
  property_count: 14
  slug: flight-create-orders-flight-order
- name: FlightSegment
  property_count: 8
  slug: flight-create-orders-flight-segment
- name: FlightStop
  property_count: 4
  slug: flight-create-orders-flight-stop
- name: FormOfIdentification
  property_count: 5
  slug: flight-create-orders-form-of-identification
- name: FormOfPayment
  property_count: 3
  slug: flight-create-orders-form-of-payment
- name: GeneralRemark
  property_count: 5
  slug: flight-create-orders-general-remark
- name: GeneralRemarkType
  property_count: 0
  slug: flight-create-orders-general-remark-type
- name: IdentityDocument
  property_count: 11
  slug: flight-create-orders-identity-document
- name: Issue
  property_count: 5
  slug: flight-create-orders-issue
- name: LocationEntry
  property_count: 0
  slug: flight-create-orders-location-entry
- name: LocationValue
  property_count: 2
  slug: flight-create-orders-location-value
- name: LoyaltyProgram
  property_count: 2
  slug: flight-create-orders-loyalty-program
- name: Name
  property_count: 4
  slug: flight-create-orders-name
- name: OperatingFlight
  property_count: 1
  slug: flight-create-orders-operating-flight
- name: OriginalFlightEndPoint
  property_count: 2
  slug: flight-create-orders-original-flight-end-point
- name: OriginalFlightStop
  property_count: 2
  slug: flight-create-orders-original-flight-stop
- name: OtherMethod
  property_count: 2
  slug: flight-create-orders-other-method
- name: OtherPaymentMethod
  property_count: 0
  slug: flight-create-orders-other-payment-method
- name: PhoneDeviceType
  property_count: 0
  slug: flight-create-orders-phone-device-type
- name: Phone
  property_count: 3
  slug: flight-create-orders-phone
- name: Price
  property_count: 6
  slug: flight-create-orders-price
- name: PricingOptionsFareType
  property_count: 0
  slug: flight-create-orders-pricing-options-fare-type
- name: Remarks
  property_count: 2
  slug: flight-create-orders-remarks
- name: Segment
  property_count: 12
  slug: flight-create-orders-segment
- name: ServiceName
  property_count: 0
  slug: flight-create-orders-service-name
- name: SliceDiceIndicator
  property_count: 0
  slug: flight-create-orders-slice-dice-indicator
- name: StakeholderGender
  property_count: 0
  slug: flight-create-orders-stakeholder-gender
- name: Stakeholder
  property_count: 5
  slug: flight-create-orders-stakeholder
- name: Tax
  property_count: 2
  slug: flight-create-orders-tax
- name: TicketingAgreementOption
  property_count: 0
  slug: flight-create-orders-ticketing-agreement-option
- name: TicketingAgreement
  property_count: 4
  slug: flight-create-orders-ticketing-agreement
- name: TravelClass
  property_count: 0
  slug: flight-create-orders-travel-class
- name: TravelerPricingFareOption
  property_count: 0
  slug: flight-create-orders-traveler-pricing-fare-option
- name: Traveler
  property_count: 9
  slug: flight-create-orders-traveler
- name: TravelerType
  property_count: 0
  slug: flight-create-orders-traveler-type
- name: VirtualCreditCardDetails
  property_count: 6
  slug: flight-create-orders-virtual-credit-card-details
- name: Collection_Meta_Link
  property_count: 2
  slug: flight-delay-prediction-collection-meta-link
- name: Delay_Prediction
  property_count: 5
  slug: flight-delay-prediction-delay-prediction
- name: Error_400
  property_count: 1
  slug: flight-delay-prediction-error-400
- name: Error_500
  property_count: 1
  slug: flight-delay-prediction-error-500
- name: Issue
  property_count: 5
  slug: flight-delay-prediction-issue
- name: PredictionResultType
  property_count: 0
  slug: flight-delay-prediction-prediction-result-type
- name: Prediction
  property_count: 2
  slug: flight-delay-prediction-prediction
- name: CurrencyDictionary
  property_count: 0
  slug: flight-inspiration-search-currency-dictionary
- name: Defaults
  property_count: 5
  slug: flight-inspiration-search-defaults
- name: Dictionaries
  property_count: 2
  slug: flight-inspiration-search-dictionaries
- name: Error_400
  property_count: 1
  slug: flight-inspiration-search-error-400
- name: Error_404
  property_count: 1
  slug: flight-inspiration-search-error-404
- name: Error_500
  property_count: 1
  slug: flight-inspiration-search-error-500
- name: FlightDestination
  property_count: 7
  slug: flight-inspiration-search-flight-destination
- name: FlightDestinations
  property_count: 4
  slug: flight-inspiration-search-flight-destinations
- name: Issue
  property_count: 5
  slug: flight-inspiration-search-issue
- name: Links
  property_count: 1
  slug: flight-inspiration-search-links
- name: LocationDictionary
  property_count: 0
  slug: flight-inspiration-search-location-dictionary
- name: LocationValue
  property_count: 2
  slug: flight-inspiration-search-location-value
- name: Meta
  property_count: 3
  slug: flight-inspiration-search-meta
- name: Price
  property_count: 1
  slug: flight-inspiration-search-price
- name: Air_Traffic
  property_count: 4
  slug: flight-most-booked-destinations-air-traffic
- name: Analytics
  property_count: 2
  slug: flight-most-booked-destinations-analytics
- name: Collection_Meta
  property_count: 2
  slug: flight-most-booked-destinations-collection-meta
- name: Error_400
  property_count: 1
  slug: flight-most-booked-destinations-error-400
- name: Error_500
  property_count: 1
  slug: flight-most-booked-destinations-error-500
- name: Flights
  property_count: 1
  slug: flight-most-booked-destinations-flights
- name: Issue
  property_count: 5
  slug: flight-most-booked-destinations-issue
- name: Travelers
  property_count: 1
  slug: flight-most-booked-destinations-travelers
- name: Air_Traffic
  property_count: 4
  slug: flight-most-traveled-destinations-air-traffic
- name: Analytics
  property_count: 2
  slug: flight-most-traveled-destinations-analytics
- name: Collection_Meta
  property_count: 2
  slug: flight-most-traveled-destinations-collection-meta
- name: Error_400
  property_count: 1
  slug: flight-most-traveled-destinations-error-400
- name: Error_500
  property_count: 1
  slug: flight-most-traveled-destinations-error-500
- name: Flights
  property_count: 1
  slug: flight-most-traveled-destinations-flights
- name: Issue
  property_count: 5
  slug: flight-most-traveled-destinations-issue
- name: Travelers
  property_count: 1
  slug: flight-most-traveled-destinations-travelers
- name: AdditionalServiceType
  property_count: 0
  slug: flight-offers-price-additional-service-type
- name: Address
  property_count: 6
  slug: flight-offers-price-address
- name: AircraftEntry
  property_count: 0
  slug: flight-offers-price-aircraft-entry
- name: AircraftEquipment
  property_count: 1
  slug: flight-offers-price-aircraft-equipment
- name: AllotmentDetails
  property_count: 2
  slug: flight-offers-price-allotment-details
- name: BaggageAllowance
  property_count: 3
  slug: flight-offers-price-baggage-allowance
- name: Bags
  property_count: 8
  slug: flight-offers-price-bags
- name: BaseName
  property_count: 3
  slug: flight-offers-price-base-name
- name: CarrierEntry
  property_count: 0
  slug: flight-offers-price-carrier-entry
- name: ChargeableCheckdBags
  property_count: 4
  slug: flight-offers-price-chargeable-checkd-bags
- name: ChargeableSeat
  property_count: 2
  slug: flight-offers-price-chargeable-seat
- name: Co2Emission
  property_count: 3
  slug: flight-offers-price-co2-emission
- name: ContactDictionary
  property_count: 4
  slug: flight-offers-price-contact-dictionary
- name: ContactPurpose
  property_count: 0
  slug: flight-offers-price-contact-purpose
- name: Contact
  property_count: 7
  slug: flight-offers-price-contact
- name: CreditCardFee
  property_count: 4
  slug: flight-offers-price-credit-card-fee
- name: CurrencyEntry
  property_count: 0
  slug: flight-offers-price-currency-entry
- name: DetailedFareRules
  property_count: 4
  slug: flight-offers-price-detailed-fare-rules
- name: Dictionaries
  property_count: 4
  slug: flight-offers-price-dictionaries
- name: Discount
  property_count: 5
  slug: flight-offers-price-discount
- name: DiscountTravelerType
  property_count: 0
  slug: flight-offers-price-discount-traveler-type
- name: DiscountType
  property_count: 0
  slug: flight-offers-price-discount-type
- name: Document
  property_count: 7
  slug: flight-offers-price-document
- name: DocumentType
  property_count: 0
  slug: flight-offers-price-document-type
- name: ElementaryPrice
  property_count: 2
  slug: flight-offers-price-elementary-price
- name: EmergencyContact
  property_count: 4
  slug: flight-offers-price-emergency-contact
- name: Error_400
  property_count: 1
  slug: flight-offers-price-error-400
- name: Error_500
  property_count: 1
  slug: flight-offers-price-error-500
- name: Extended_Price
  property_count: 10
  slug: flight-offers-price-extended-price
- name: FareRules
  property_count: 2
  slug: flight-offers-price-fare-rules
- name: Fee
  property_count: 2
  slug: flight-offers-price-fee
- name: FeeType
  property_count: 0
  slug: flight-offers-price-fee-type
- name: FlightEndPoint
  property_count: 3
  slug: flight-offers-price-flight-end-point
- name: FlightOfferPricingIn
  property_count: 4
  slug: flight-offers-price-flight-offer-pricing-in
- name: FlightOfferPricingOut
  property_count: 3
  slug: flight-offers-price-flight-offer-pricing-out
- name: FlightOffer
  property_count: 16
  slug: flight-offers-price-flight-offer
- name: FlightOfferSource
  property_count: 0
  slug: flight-offers-price-flight-offer-source
- name: FlightSegment
  property_count: 8
  slug: flight-offers-price-flight-segment
- name: FlightStop
  property_count: 4
  slug: flight-offers-price-flight-stop
- name: IdentityDocument
  property_count: 11
  slug: flight-offers-price-identity-document
- name: Issue
  property_count: 5
  slug: flight-offers-price-issue
- name: LocationEntry
  property_count: 0
  slug: flight-offers-price-location-entry
- name: LocationValue
  property_count: 2
  slug: flight-offers-price-location-value
- name: LoyaltyProgram
  property_count: 2
  slug: flight-offers-price-loyalty-program
- name: Name
  property_count: 4
  slug: flight-offers-price-name
- name: OperatingFlight
  property_count: 1
  slug: flight-offers-price-operating-flight
- name: OriginalFlightEndPoint
  property_count: 2
  slug: flight-offers-price-original-flight-end-point
- name: OriginalFlightStop
  property_count: 2
  slug: flight-offers-price-original-flight-stop
- name: OtherServices
  property_count: 6
  slug: flight-offers-price-other-services
- name: PaymentBrand
  property_count: 0
  slug: flight-offers-price-payment-brand
- name: PhoneDeviceType
  property_count: 0
  slug: flight-offers-price-phone-device-type
- name: Phone
  property_count: 3
  slug: flight-offers-price-phone
- name: Price
  property_count: 6
  slug: flight-offers-price-price
- name: PricingOptionsFareType
  property_count: 0
  slug: flight-offers-price-pricing-options-fare-type
- name: Segment
  property_count: 12
  slug: flight-offers-price-segment
- name: ServiceName
  property_count: 0
  slug: flight-offers-price-service-name
- name: SliceDiceIndicator
  property_count: 0
  slug: flight-offers-price-slice-dice-indicator
- name: StakeholderGender
  property_count: 0
  slug: flight-offers-price-stakeholder-gender
- name: Stakeholder
  property_count: 5
  slug: flight-offers-price-stakeholder
- name: Tax
  property_count: 2
  slug: flight-offers-price-tax
- name: TermAndCondition
  property_count: 5
  slug: flight-offers-price-term-and-condition
- name: TravelClass
  property_count: 0
  slug: flight-offers-price-travel-class
- name: TravelerPricingFareOption
  property_count: 0
  slug: flight-offers-price-traveler-pricing-fare-option
- name: Traveler
  property_count: 9
  slug: flight-offers-price-traveler
- name: TravelerType
  property_count: 0
  slug: flight-offers-price-traveler-type
- name: AdditionalServiceType
  property_count: 0
  slug: flight-offers-search-additional-service-type
- name: AircraftEntry
  property_count: 0
  slug: flight-offers-search-aircraft-entry
- name: AircraftEquipment
  property_count: 1
  slug: flight-offers-search-aircraft-equipment
- name: AllotmentDetails
  property_count: 2
  slug: flight-offers-search-allotment-details
- name: BaggageAllowance
  property_count: 3
  slug: flight-offers-search-baggage-allowance
- name: CabinRestriction
  property_count: 2
  slug: flight-offers-search-cabin-restriction
- name: CarrierEntry
  property_count: 0
  slug: flight-offers-search-carrier-entry
- name: CarrierRestrictions
  property_count: 3
  slug: flight-offers-search-carrier-restrictions
- name: ChargeableCheckdBags
  property_count: 4
  slug: flight-offers-search-chargeable-checkd-bags
- name: ChargeableSeat
  property_count: 2
  slug: flight-offers-search-chargeable-seat
- name: Co2Emission
  property_count: 3
  slug: flight-offers-search-co2-emission
- name: Collection_Meta_Link
  property_count: 2
  slug: flight-offers-search-collection-meta-link
- name: Collection_Meta
  property_count: 2
  slug: flight-offers-search-collection-meta
- name: ConnectionRestriction
  property_count: 4
  slug: flight-offers-search-connection-restriction
- name: Coverage
  property_count: 0
  slug: flight-offers-search-coverage
- name: CurrencyEntry
  property_count: 0
  slug: flight-offers-search-currency-entry
- name: DateTimeRange
  property_count: 4
  slug: flight-offers-search-date-time-range
- name: DateTimeType
  property_count: 2
  slug: flight-offers-search-date-time-type
- name: Dictionaries
  property_count: 4
  slug: flight-offers-search-dictionaries
- name: Error_400
  property_count: 1
  slug: flight-offers-search-error-400
- name: Error_500
  property_count: 1
  slug: flight-offers-search-error-500
- name: Extended_CabinRestriction
  property_count: 3
  slug: flight-offers-search-extended-cabin-restriction
- name: Extended_Price
  property_count: 10
  slug: flight-offers-search-extended-price
- name: ExtendedPricingOptions
  property_count: 4
  slug: flight-offers-search-extended-pricing-options
- name: Extended_TravelerInfo
  property_count: 3
  slug: flight-offers-search-extended-traveler-info
- name: Fee
  property_count: 2
  slug: flight-offers-search-fee
- name: FeeType
  property_count: 0
  slug: flight-offers-search-fee-type
- name: FlightEndPoint
  property_count: 3
  slug: flight-offers-search-flight-end-point
- name: FlightFilters
  property_count: 9
  slug: flight-offers-search-flight-filters
- name: FlightOffer
  property_count: 16
  slug: flight-offers-search-flight-offer
- name: FlightOfferSource
  property_count: 0
  slug: flight-offers-search-flight-offer-source
- name: FlightSegment
  property_count: 8
  slug: flight-offers-search-flight-segment
- name: FlightStop
  property_count: 4
  slug: flight-offers-search-flight-stop
- name: GetFlightOffersQuery
  property_count: 5
  slug: flight-offers-search-get-flight-offers-query
- name: Issue
  property_count: 5
  slug: flight-offers-search-issue
- name: LocationEntry
  property_count: 0
  slug: flight-offers-search-location-entry
- name: LocationValue
  property_count: 2
  slug: flight-offers-search-location-value
- name: OperatingFlight
  property_count: 1
  slug: flight-offers-search-operating-flight
- name: OriginDestinationLight
  property_count: 5
  slug: flight-offers-search-origin-destination-light
- name: OriginDestination
  property_count: 11
  slug: flight-offers-search-origin-destination
- name: OriginalFlightEndPoint
  property_count: 2
  slug: flight-offers-search-original-flight-end-point
- name: OriginalFlightStop
  property_count: 2
  slug: flight-offers-search-original-flight-stop
- name: Price
  property_count: 6
  slug: flight-offers-search-price
- name: PricingOptionsFareType
  property_count: 0
  slug: flight-offers-search-pricing-options-fare-type
- name: SearchCriteria
  property_count: 9
  slug: flight-offers-search-search-criteria
- name: Segment
  property_count: 12
  slug: flight-offers-search-segment
- name: ServiceName
  property_count: 0
  slug: flight-offers-search-service-name
- name: SliceDiceIndicator
  property_count: 0
  slug: flight-offers-search-slice-dice-indicator
- name: Tax
  property_count: 2
  slug: flight-offers-search-tax
- name: TravelClass
  property_count: 0
  slug: flight-offers-search-travel-class
- name: TravelerInfo
  property_count: 3
  slug: flight-offers-search-traveler-info
- name: TravelerPricingFareOption
  property_count: 0
  slug: flight-offers-search-traveler-pricing-fare-option
- name: TravelerType
  property_count: 0
  slug: flight-offers-search-traveler-type
- name: AdditionalServiceType
  property_count: 0
  slug: flight-order-management-additional-service-type
- name: Address
  property_count: 6
  slug: flight-order-management-address
- name: AirTravelDocumentCommon
  property_count: 3
  slug: flight-order-management-air-travel-document-common
- name: AirTravelDocument
  property_count: 5
  slug: flight-order-management-air-travel-document
- name: AircraftEntry
  property_count: 0
  slug: flight-order-management-aircraft-entry
- name: AircraftEquipment
  property_count: 1
  slug: flight-order-management-aircraft-equipment
- name: AirlineRemark
  property_count: 6
  slug: flight-order-management-airline-remark
- name: AirlineRemarkType
  property_count: 0
  slug: flight-order-management-airline-remark-type
- name: AllotmentDetails
  property_count: 2
  slug: flight-order-management-allotment-details
- name: AssociatedRecordCommon
  property_count: 3
  slug: flight-order-management-associated-record-common
- name: AssociatedRecord
  property_count: 4
  slug: flight-order-management-associated-record
- name: AutomatedProcessCode
  property_count: 0
  slug: flight-order-management-automated-process-code
- name: AutomatedProcessCommon
  property_count: 3
  slug: flight-order-management-automated-process-common
- name: AutomatedProcess
  property_count: 6
  slug: flight-order-management-automated-process
- name: B2bWallet
  property_count: 6
  slug: flight-order-management-b2b-wallet
- name: BaggageAllowance
  property_count: 3
  slug: flight-order-management-baggage-allowance
- name: BaseName
  property_count: 3
  slug: flight-order-management-base-name
- name: CarrierEntry
  property_count: 0
  slug: flight-order-management-carrier-entry
- name: ChargeableCheckdBags
  property_count: 4
  slug: flight-order-management-chargeable-checkd-bags
- name: ChargeableSeat
  property_count: 2
  slug: flight-order-management-chargeable-seat
- name: Co2Emission
  property_count: 3
  slug: flight-order-management-co2-emission
- name: Collection_Meta_Link
  property_count: 2
  slug: flight-order-management-collection-meta-link
- name: ContactDictionary
  property_count: 4
  slug: flight-order-management-contact-dictionary
- name: ContactPurpose
  property_count: 0
  slug: flight-order-management-contact-purpose
- name: Contact
  property_count: 7
  slug: flight-order-management-contact
- name: CreditCardBrand
  property_count: 0
  slug: flight-order-management-credit-card-brand
- name: CreditCardCommon
  property_count: 4
  slug: flight-order-management-credit-card-common
- name: CreditCard
  property_count: 6
  slug: flight-order-management-credit-card
- name: CurrencyEntry
  property_count: 0
  slug: flight-order-management-currency-entry
- name: Dictionaries
  property_count: 4
  slug: flight-order-management-dictionaries
- name: Discount
  property_count: 5
  slug: flight-order-management-discount
- name: DiscountTravelerType
  property_count: 0
  slug: flight-order-management-discount-traveler-type
- name: DiscountType
  property_count: 0
  slug: flight-order-management-discount-type
- name: Document
  property_count: 7
  slug: flight-order-management-document
- name: DocumentType
  property_count: 0
  slug: flight-order-management-document-type
- name: ElementaryPrice
  property_count: 2
  slug: flight-order-management-elementary-price
- name: EmergencyContact
  property_count: 4
  slug: flight-order-management-emergency-contact
- name: Error_400
  property_count: 1
  slug: flight-order-management-error-400
- name: Error_404
  property_count: 1
  slug: flight-order-management-error-404
- name: Error_500
  property_count: 1
  slug: flight-order-management-error-500
- name: Extended_Price
  property_count: 10
  slug: flight-order-management-extended-price
- name: Fee
  property_count: 2
  slug: flight-order-management-fee
- name: FeeType
  property_count: 0
  slug: flight-order-management-fee-type
- name: FlightEndPoint
  property_count: 3
  slug: flight-order-management-flight-end-point
- name: FlightOffer
  property_count: 16
  slug: flight-order-management-flight-offer
- name: FlightOfferSource
  property_count: 0
  slug: flight-order-management-flight-offer-source
- name: FlightOrder
  property_count: 14
  slug: flight-order-management-flight-order
- name: FlightSegment
  property_count: 11
  slug: flight-order-management-flight-segment
- name: FlightStop
  property_count: 4
  slug: flight-order-management-flight-stop
- name: FormOfIdentification
  property_count: 5
  slug: flight-order-management-form-of-identification
- name: FormOfPayment
  property_count: 3
  slug: flight-order-management-form-of-payment
- name: GeneralRemark
  property_count: 5
  slug: flight-order-management-general-remark
- name: GeneralRemarkType
  property_count: 0
  slug: flight-order-management-general-remark-type
- name: IdentityDocument
  property_count: 11
  slug: flight-order-management-identity-document
- name: Issue
  property_count: 5
  slug: flight-order-management-issue
- name: LocationEntry
  property_count: 0
  slug: flight-order-management-location-entry
- name: LocationValue
  property_count: 2
  slug: flight-order-management-location-value
- name: LoyaltyProgram
  property_count: 2
  slug: flight-order-management-loyalty-program
- name: Name
  property_count: 4
  slug: flight-order-management-name
- name: OperatingFlight
  property_count: 1
  slug: flight-order-management-operating-flight
- name: OriginalFlightEndPoint
  property_count: 2
  slug: flight-order-management-original-flight-end-point
- name: OriginalFlightStop
  property_count: 2
  slug: flight-order-management-original-flight-stop
- name: OtherMethod
  property_count: 2
  slug: flight-order-management-other-method
- name: OtherPaymentMethod
  property_count: 0
  slug: flight-order-management-other-payment-method
- name: PhoneDeviceType
  property_count: 0
  slug: flight-order-management-phone-device-type
- name: Phone
  property_count: 3
  slug: flight-order-management-phone
- name: Price
  property_count: 6
  slug: flight-order-management-price
- name: PricingOptionsFareType
  property_count: 0
  slug: flight-order-management-pricing-options-fare-type
- name: Remarks
  property_count: 2
  slug: flight-order-management-remarks
- name: Segment
  property_count: 15
  slug: flight-order-management-segment
- name: ServiceName
  property_count: 0
  slug: flight-order-management-service-name
- name: SliceDiceIndicator
  property_count: 0
  slug: flight-order-management-slice-dice-indicator
- name: StakeholderGender
  property_count: 0
  slug: flight-order-management-stakeholder-gender
- name: Stakeholder
  property_count: 5
  slug: flight-order-management-stakeholder
- name: Tax
  property_count: 2
  slug: flight-order-management-tax
- name: TicketingAgreementOption
  property_count: 0
  slug: flight-order-management-ticketing-agreement-option
- name: TicketingAgreement
  property_count: 4
  slug: flight-order-management-ticketing-agreement
- name: TravelClass
  property_count: 0
  slug: flight-order-management-travel-class
- name: TravelerPricingFareOption
  property_count: 0
  slug: flight-order-management-traveler-pricing-fare-option
- name: Traveler
  property_count: 9
  slug: flight-order-management-traveler
- name: TravelerType
  property_count: 0
  slug: flight-order-management-traveler-type
- name: VirtualCreditCardDetails
  property_count: 6
  slug: flight-order-management-virtual-credit-card-details
- name: Error_400
  property_count: 1
  slug: flight-price-analysis-error-400
- name: Error_500
  property_count: 1
  slug: flight-price-analysis-error-500
- name: itinerary-price-metric
  property_count: 8
  slug: flight-price-analysis-itinerary-price-metric
- name: Warning
  property_count: 4
  slug: flight-price-analysis-warning
- name: Address
  property_count: 5
  slug: hotel-booking-address
- name: ArrivalFlightDetails
  property_count: 4
  slug: hotel-booking-arrival-flight-details
- name: CreateHotelBooking
  property_count: 4
  slug: hotel-booking-create-hotel-booking
- name: Guest
  property_count: 7
  slug: hotel-booking-guest
- name: guests
  property_count: 2
  slug: hotel-booking-guests
- name: HotelBooking
  property_count: 10
  slug: hotel-booking-hotel-booking
- name: Hotel_Contact
  property_count: 3
  slug: hotel-booking-hotel-contact
- name: HotelOffer
  property_count: 13
  slug: hotel-booking-hotel-offer
- name: HotelOrder
  property_count: 6
  slug: hotel-booking-hotel-order
- name: HotelProduct_DepositPolicy
  property_count: 4
  slug: hotel-booking-hotel-product-deposit-policy
- name: HotelProduct_PaymentPolicy
  property_count: 2
  slug: hotel-booking-hotel-product-payment-policy
- name: HotelProduct
  property_count: 11
  slug: hotel-booking-hotel-product
- name: PaymentInput
  property_count: 3
  slug: hotel-booking-payment-input
- name: PaymentOutput
  property_count: 5
  slug: hotel-booking-payment-output
- name: Price
  property_count: 5
  slug: hotel-booking-price
- name: QualifiedFreeText
  property_count: 2
  slug: hotel-booking-qualified-free-text
- name: roomAssociation
  property_count: 3
  slug: hotel-booking-room-association
- name: AssociatedRecord
  property_count: 2
  slug: hotel-booking-v1-associated-record
- name: Contact
  property_count: 2
  slug: hotel-booking-v1-contact
- name: HotelBookingLight
  property_count: 5
  slug: hotel-booking-v1-hotel-booking-light
- name: Name
  property_count: 3
  slug: hotel-booking-v1-name
- name: Payment
  property_count: 3
  slug: hotel-booking-v1-payment
- name: Stakeholder
  property_count: 4
  slug: hotel-booking-v1-stakeholder
- name: Warning
  property_count: 3
  slug: hotel-booking-v1-warning
- name: Warning
  property_count: 7
  slug: hotel-booking-warning
- name: GeoCode
  property_count: 2
  slug: hotel-content-geo-code
- name: HotelAddress
  property_count: 5
  slug: hotel-content-hotel-address
- name: HotelBasicInfo
  property_count: 5
  slug: hotel-content-hotel-basic-info
- name: HotelContact
  property_count: 4
  slug: hotel-content-hotel-contact
- name: HotelContentResponse
  property_count: 2
  slug: hotel-content-hotel-content-response
- name: HotelContent
  property_count: 11
  slug: hotel-content-hotel-content
- name: HotelDescription
  property_count: 2
  slug: hotel-content-hotel-description
- name: HotelMediaData
  property_count: 2
  slug: hotel-content-hotel-media-data
- name: HotelMediaItem
  property_count: 9
  slug: hotel-content-hotel-media-item
- name: HotelMediaResponse
  property_count: 2
  slug: hotel-content-hotel-media-response
- name: MediaAsset
  property_count: 3
  slug: hotel-content-media-asset
- name: Error_400
  property_count: 1
  slug: hotel-list-error-400
- name: Error_404
  property_count: 1
  slug: hotel-list-error-404
- name: Error_500
  property_count: 1
  slug: hotel-list-error-500
- name: Hotel
  property_count: 10
  slug: hotel-list-hotel
- name: HotelSearchResponse
  property_count: 2
  slug: hotel-list-hotel-search-response
- name: Meta
  property_count: 3
  slug: hotel-list-meta
- name: CollectionLinks
  property_count: 6
  slug: hotel-ratings-collection-links
- name: CollectionMeta
  property_count: 2
  slug: hotel-ratings-collection-meta
- name: ErrorSource
  property_count: 3
  slug: hotel-ratings-error-source
- name: Error400
  property_count: 1
  slug: hotel-ratings-error400
- name: Error401
  property_count: 1
  slug: hotel-ratings-error401
- name: Error500
  property_count: 1
  slug: hotel-ratings-error500
- name: HotelSentiment
  property_count: 6
  slug: hotel-ratings-hotel-sentiment
- name: Score
  property_count: 0
  slug: hotel-ratings-score
- name: WarningNotFound
  property_count: 5
  slug: hotel-ratings-warning-not-found
- name: Warning
  property_count: 5
  slug: hotel-ratings-warning
- name: BoardType
  property_count: 0
  slug: hotel-search-board-type
- name: CancellationType
  property_count: 0
  slug: hotel-search-cancellation-type
- name: Error_Source
  property_count: 3
  slug: hotel-search-error-source
- name: HotelOffer
  property_count: 16
  slug: hotel-search-hotel-offer
- name: HotelOffers
  property_count: 5
  slug: hotel-search-hotel-offers
- name: HotelProduct_CancellationPolicy
  property_count: 6
  slug: hotel-search-hotel-product-cancellation-policy
- name: HotelProduct_CheckInOutPolicy
  property_count: 4
  slug: hotel-search-hotel-product-check-in-out-policy
- name: HotelProduct_Commission
  property_count: 3
  slug: hotel-search-hotel-product-commission
- name: HotelProduct_DepositPolicy
  property_count: 4
  slug: hotel-search-hotel-product-deposit-policy
- name: HotelProduct_EstimatedRoomType
  property_count: 3
  slug: hotel-search-hotel-product-estimated-room-type
- name: HotelProduct_GuaranteePolicy
  property_count: 2
  slug: hotel-search-hotel-product-guarantee-policy
- name: HotelProduct_Guests
  property_count: 2
  slug: hotel-search-hotel-product-guests
- name: HotelProduct_HoldPolicy
  property_count: 1
  slug: hotel-search-hotel-product-hold-policy
- name: HotelProduct_HotelPrice
  property_count: 7
  slug: hotel-search-hotel-product-hotel-price
- name: HotelProduct_PaymentPolicy
  property_count: 2
  slug: hotel-search-hotel-product-payment-policy
- name: HotelProduct_PolicyDetails
  property_count: 7
  slug: hotel-search-hotel-product-policy-details
- name: HotelProduct_PriceVariation
  property_count: 7
  slug: hotel-search-hotel-product-price-variation
- name: HotelProduct_PriceVariations
  property_count: 2
  slug: hotel-search-hotel-product-price-variations
- name: HotelProduct_RateFamily
  property_count: 2
  slug: hotel-search-hotel-product-rate-family
- name: HotelProduct_RoomDetails
  property_count: 3
  slug: hotel-search-hotel-product-room-details
- name: Hotel
  property_count: 6
  slug: hotel-search-hotel
- name: Markup
  property_count: 1
  slug: hotel-search-markup
- name: Method
  property_count: 0
  slug: hotel-search-method
- name: MultiResponse
  property_count: 1
  slug: hotel-search-multi-response
- name: PaymentType
  property_count: 0
  slug: hotel-search-payment-type
- name: Price
  property_count: 5
  slug: hotel-search-price
- name: PricingResponse
  property_count: 1
  slug: hotel-search-pricing-response
- name: QualifiedFreeText
  property_count: 2
  slug: hotel-search-qualified-free-text
- name: Tax
  property_count: 8
  slug: hotel-search-tax
- name: Type
  property_count: 0
  slug: hotel-search-type
- name: category-rated-areas
  property_count: 4
  slug: location-score-category-rated-areas
- name: Meta
  property_count: 2
  slug: location-score-meta
- name: response_error
  property_count: 1
  slug: location-score-response-error
- name: response_locationScore
  property_count: 3
  slug: location-score-response-location-score
- name: Warning
  property_count: 4
  slug: location-score-warning
- name: AircraftEquipment
  property_count: 1
  slug: on-demand-flight-status-aircraft-equipment
- name: Arrival
  property_count: 3
  slug: on-demand-flight-status-arrival
- name: Collection_Meta
  property_count: 2
  slug: on-demand-flight-status-collection-meta
- name: DatedFlight
  property_count: 6
  slug: on-demand-flight-status-dated-flight
- name: Delay
  property_count: 1
  slug: on-demand-flight-status-delay
- name: Departure
  property_count: 3
  slug: on-demand-flight-status-departure
- name: Error_400
  property_count: 1
  slug: on-demand-flight-status-error-400
- name: Error_401
  property_count: 1
  slug: on-demand-flight-status-error-401
- name: Error_500
  property_count: 1
  slug: on-demand-flight-status-error-500
- name: FlightDesignator
  property_count: 3
  slug: on-demand-flight-status-flight-designator
- name: FlightPoint
  property_count: 3
  slug: on-demand-flight-status-flight-point
- name: Gate
  property_count: 1
  slug: on-demand-flight-status-gate
- name: Issue
  property_count: 5
  slug: on-demand-flight-status-issue
- name: Leg
  property_count: 4
  slug: on-demand-flight-status-leg
- name: Partnership
  property_count: 1
  slug: on-demand-flight-status-partnership
- name: Segment
  property_count: 4
  slug: on-demand-flight-status-segment
- name: Terminal
  property_count: 1
  slug: on-demand-flight-status-terminal
- name: Timing
  property_count: 3
  slug: on-demand-flight-status-timing
- name: Collection_Meta
  property_count: 2
  slug: points-of-interest-collection-meta
- name: Error_400
  property_count: 1
  slug: points-of-interest-error-400
- name: Error_404
  property_count: 1
  slug: points-of-interest-error-404
- name: Error_500
  property_count: 1
  slug: points-of-interest-error-500
- name: GeoCode
  property_count: 2
  slug: points-of-interest-geo-code
- name: Issue
  property_count: 5
  slug: points-of-interest-issue
- name: Links
  property_count: 2
  slug: points-of-interest-links
- name: Location
  property_count: 9
  slug: points-of-interest-location
- name: Collection_Meta
  property_count: 2
  slug: safe-place-collection-meta
- name: Error_400
  property_count: 1
  slug: safe-place-error-400
- name: Error_404
  property_count: 1
  slug: safe-place-error-404
- name: Error_500
  property_count: 1
  slug: safe-place-error-500
- name: GeoCode
  property_count: 2
  slug: safe-place-geo-code
- name: Issue
  property_count: 5
  slug: safe-place-issue
- name: Links
  property_count: 3
  slug: safe-place-links
- name: Location
  property_count: 6
  slug: safe-place-location
- name: SafetyRatedLocation
  property_count: 7
  slug: safe-place-safety-rated-location
- name: SafetyScore
  property_count: 7
  slug: safe-place-safety-score
- name: AdditionalServiceType
  property_count: 0
  slug: seatmap-display-additional-service-type
- name: Address
  property_count: 9
  slug: seatmap-display-address
- name: AircraftCabinAmenities_Beverage
  property_count: 2
  slug: seatmap-display-aircraft-cabin-amenities-beverage
- name: AircraftCabinAmenities_Entertainment
  property_count: 2
  slug: seatmap-display-aircraft-cabin-amenities-entertainment
- name: AircraftCabinAmenities_Food
  property_count: 2
  slug: seatmap-display-aircraft-cabin-amenities-food
- name: AircraftCabinAmenities_Power
  property_count: 3
  slug: seatmap-display-aircraft-cabin-amenities-power
- name: AircraftCabinAmenities
  property_count: 6
  slug: seatmap-display-aircraft-cabin-amenities
- name: AircraftCabinAmenities_Wifi
  property_count: 2
  slug: seatmap-display-aircraft-cabin-amenities-wifi
- name: AircraftEquipment
  property_count: 1
  slug: seatmap-display-aircraft-equipment
- name: Amenity_Media
  property_count: 4
  slug: seatmap-display-amenity-media
- name: Amenity
  property_count: 1
  slug: seatmap-display-amenity
- name: Amenity_Seat
  property_count: 5
  slug: seatmap-display-amenity-seat
- name: AvailableSeatsCounter
  property_count: 2
  slug: seatmap-display-available-seats-counter
- name: BaggageAllowance
  property_count: 4
  slug: seatmap-display-baggage-allowance
- name: BaseName
  property_count: 3
  slug: seatmap-display-base-name
- name: Co2Emission
  property_count: 3
  slug: seatmap-display-co2-emission
- name: Collection_Meta
  property_count: 2
  slug: seatmap-display-collection-meta
- name: ContactDictionary
  property_count: 3
  slug: seatmap-display-contact-dictionary
- name: ContactPurpose
  property_count: 0
  slug: seatmap-display-contact-purpose
- name: Contact
  property_count: 6
  slug: seatmap-display-contact
- name: Coordinates
  property_count: 2
  slug: seatmap-display-coordinates
- name: DeckConfiguration
  property_count: 9
  slug: seatmap-display-deck-configuration
- name: Deck
  property_count: 4
  slug: seatmap-display-deck
- name: Discount
  property_count: 5
  slug: seatmap-display-discount
- name: DiscountTravelerType
  property_count: 0
  slug: seatmap-display-discount-traveler-type
- name: DiscountType
  property_count: 0
  slug: seatmap-display-discount-type
- name: Document
  property_count: 7
  slug: seatmap-display-document
- name: DocumentType
  property_count: 0
  slug: seatmap-display-document-type
- name: ElementaryPrice
  property_count: 2
  slug: seatmap-display-elementary-price
- name: EmergencyContact
  property_count: 4
  slug: seatmap-display-emergency-contact
- name: Error_400
  property_count: 1
  slug: seatmap-display-error-400
- name: Error_404
  property_count: 1
  slug: seatmap-display-error-404
- name: Error_500
  property_count: 1
  slug: seatmap-display-error-500
- name: Extended_Price
  property_count: 9
  slug: seatmap-display-extended-price
- name: FacilityDictionary
  property_count: 0
  slug: seatmap-display-facility-dictionary
- name: Facility
  property_count: 5
  slug: seatmap-display-facility
- name: FareRules
  property_count: 2
  slug: seatmap-display-fare-rules
- name: Fee
  property_count: 2
  slug: seatmap-display-fee
- name: FeeType
  property_count: 0
  slug: seatmap-display-fee-type
- name: FlightEndPoint
  property_count: 3
  slug: seatmap-display-flight-end-point
- name: FlightOffer
  property_count: 16
  slug: seatmap-display-flight-offer
- name: FlightOfferSource
  property_count: 0
  slug: seatmap-display-flight-offer-source
- name: FlightSegment
  property_count: 8
  slug: seatmap-display-flight-segment
- name: FlightStop
  property_count: 5
  slug: seatmap-display-flight-stop
- name: IdentityDocument
  property_count: 11
  slug: seatmap-display-identity-document
- name: Issue
  property_count: 5
  slug: seatmap-display-issue
- name: Link
  property_count: 3
  slug: seatmap-display-link
- name: LocationEntry
  property_count: 0
  slug: seatmap-display-location-entry
- name: LocationValue
  property_count: 2
  slug: seatmap-display-location-value
- name: LoyaltyProgram
  property_count: 2
  slug: seatmap-display-loyalty-program
- name: Name
  property_count: 4
  slug: seatmap-display-name
- name: OperatingFlight
  property_count: 3
  slug: seatmap-display-operating-flight
- name: PhoneDeviceType
  property_count: 0
  slug: seatmap-display-phone-device-type
- name: Phone
  property_count: 9
  slug: seatmap-display-phone
- name: Price
  property_count: 5
  slug: seatmap-display-price
- name: PricingOptionsFareType
  property_count: 0
  slug: seatmap-display-pricing-options-fare-type
- name: QualifiedFreeText
  property_count: 2
  slug: seatmap-display-qualified-free-text
- name: SeatCharacteristicDictionary
  property_count: 0
  slug: seatmap-display-seat-characteristic-dictionary
- name: SeatMap
  property_count: 15
  slug: seatmap-display-seat-map
- name: Seat
  property_count: 5
  slug: seatmap-display-seat
- name: SeatmapTravelerPricing
  property_count: 3
  slug: seatmap-display-seatmap-traveler-pricing
- name: Segment
  property_count: 12
  slug: seatmap-display-segment
- name: ServiceName
  property_count: 0
  slug: seatmap-display-service-name
- name: SliceDiceIndicator
  property_count: 0
  slug: seatmap-display-slice-dice-indicator
- name: StakeholderGender
  property_count: 0
  slug: seatmap-display-stakeholder-gender
- name: Stakeholder
  property_count: 5
  slug: seatmap-display-stakeholder
- name: Tax
  property_count: 2
  slug: seatmap-display-tax
- name: TermAndCondition
  property_count: 5
  slug: seatmap-display-term-and-condition
- name: TravelClass
  property_count: 0
  slug: seatmap-display-travel-class
- name: TravelerPricingFareOption
  property_count: 0
  slug: seatmap-display-traveler-pricing-fare-option
- name: Traveler
  property_count: 9
  slug: seatmap-display-traveler
- name: TravelerType
  property_count: 0
  slug: seatmap-display-traveler-type
- name: Activity
  property_count: 12
  slug: tours-and-activities-activity
- name: Collection_Meta
  property_count: 2
  slug: tours-and-activities-collection-meta
- name: ElementaryPrice
  property_count: 2
  slug: tours-and-activities-elementary-price
- name: Error_400
  property_count: 1
  slug: tours-and-activities-error-400
- name: Error_404
  property_count: 1
  slug: tours-and-activities-error-404
- name: Error_500
  property_count: 1
  slug: tours-and-activities-error-500
- name: GeoCode
  property_count: 2
  slug: tours-and-activities-geo-code
- name: Issue
  property_count: 5
  slug: tours-and-activities-issue
- name: Link
  property_count: 2
  slug: tours-and-activities-link
- name: AddressCommon
  property_count: 5
  slug: transfer-book-address-common
- name: Address
  property_count: 7
  slug: transfer-book-address
- name: Agency
  property_count: 1
  slug: transfer-book-agency
- name: Baggage
  property_count: 2
  slug: transfer-book-baggage
- name: CancellationRule
  property_count: 7
  slug: transfer-book-cancellation-rule
- name: Contact
  property_count: 2
  slug: transfer-book-contact
- name: ContactWithAddress
  property_count: 3
  slug: transfer-book-contact-with-address
- name: Corporation
  property_count: 2
  slug: transfer-book-corporation
- name: CreditCard
  property_count: 5
  slug: transfer-book-credit-card
- name: DiscountCode
  property_count: 2
  slug: transfer-book-discount-code
- name: Distance
  property_count: 2
  slug: transfer-book-distance
- name: Equipment
  property_count: 8
  slug: transfer-book-equipment
- name: Error_400
  property_count: 1
  slug: transfer-book-error-400
- name: Error_401
  property_count: 1
  slug: transfer-book-error-401
- name: Error_500
  property_count: 1
  slug: transfer-book-error-500
- name: ExtraService
  property_count: 10
  slug: transfer-book-extra-service
- name: Fee
  property_count: 3
  slug: transfer-book-fee
- name: Issue
  property_count: 5
  slug: transfer-book-issue
- name: Location
  property_count: 6
  slug: transfer-book-location
- name: LoyaltyNumber
  property_count: 2
  slug: transfer-book-loyalty-number
- name: Name
  property_count: 4
  slug: transfer-book-name
- name: PartnerInfo
  property_count: 1
  slug: transfer-book-partner-info
- name: PassengerCharacteristics
  property_count: 2
  slug: transfer-book-passenger-characteristics
- name: Passenger
  property_count: 6
  slug: transfer-book-passenger
- name: Payment
  property_count: 4
  slug: transfer-book-payment
- name: PointsAndCash
  property_count: 1
  slug: transfer-book-points-and-cash
- name: Quotation
  property_count: 9
  slug: transfer-book-quotation
- name: Seat
  property_count: 3
  slug: transfer-book-seat
- name: ServiceProvider
  property_count: 8
  slug: transfer-book-service-provider
- name: StopOver
  property_count: 3
  slug: transfer-book-stop-over
- name: Tax
  property_count: 5
  slug: transfer-book-tax
- name: TransferOrder
  property_count: 6
  slug: transfer-book-transfer-order
- name: TransferReservation
  property_count: 23
  slug: transfer-book-transfer-reservation
- name: Transfer
  property_count: 17
  slug: transfer-book-transfer
- name: TransportationType
  property_count: 0
  slug: transfer-book-transportation-type
- name: TravelSegmentLocation
  property_count: 3
  slug: transfer-book-travel-segment-location
- name: TravelSegment
  property_count: 4
  slug: transfer-book-travel-segment
- name: Vehicle
  property_count: 6
  slug: transfer-book-vehicle
- name: Error_400
  property_count: 1
  slug: transfer-management-error-400
- name: Error_401
  property_count: 1
  slug: transfer-management-error-401
- name: Error_404
  property_count: 1
  slug: transfer-management-error-404
- name: Error_500
  property_count: 1
  slug: transfer-management-error-500
- name: Issue
  property_count: 5
  slug: transfer-management-issue
- name: TransferCancellation
  property_count: 2
  slug: transfer-management-transfer-cancellation
- name: AddressCommon
  property_count: 5
  slug: transfer-search-address-common
- name: Address
  property_count: 7
  slug: transfer-search-address
- name: Baggage
  property_count: 2
  slug: transfer-search-baggage
- name: CancellationRule
  property_count: 7
  slug: transfer-search-cancellation-rule
- name: Contact
  property_count: 2
  slug: transfer-search-contact
- name: ContactWithAddress
  property_count: 3
  slug: transfer-search-contact-with-address
- name: DiscountCode
  property_count: 2
  slug: transfer-search-discount-code
- name: Distance
  property_count: 2
  slug: transfer-search-distance
- name: Equipment
  property_count: 8
  slug: transfer-search-equipment
- name: Error_400
  property_count: 1
  slug: transfer-search-error-400
- name: Error_401
  property_count: 1
  slug: transfer-search-error-401
- name: Error_500
  property_count: 1
  slug: transfer-search-error-500
- name: ExtraService
  property_count: 10
  slug: transfer-search-extra-service
- name: Fee
  property_count: 3
  slug: transfer-search-fee
- name: Issue
  property_count: 5
  slug: transfer-search-issue
- name: Location
  property_count: 6
  slug: transfer-search-location
- name: PartnerInfo
  property_count: 1
  slug: transfer-search-partner-info
- name: PassengerCharacteristics
  property_count: 2
  slug: transfer-search-passenger-characteristics
- name: PointsAndCash
  property_count: 1
  slug: transfer-search-points-and-cash
- name: Quotation
  property_count: 9
  slug: transfer-search-quotation
- name: Seat
  property_count: 3
  slug: transfer-search-seat
- name: ServiceProvider
  property_count: 8
  slug: transfer-search-service-provider
- name: StopOverRequest
  property_count: 12
  slug: transfer-search-stop-over-request
- name: StopOver
  property_count: 3
  slug: transfer-search-stop-over
- name: Tax
  property_count: 5
  slug: transfer-search-tax
- name: TransferOfferPost
  property_count: 22
  slug: transfer-search-transfer-offer-post
- name: TransferOffer
  property_count: 20
  slug: transfer-search-transfer-offer
- name: TransportationType
  property_count: 0
  slug: transfer-search-transportation-type
- name: TravelSegmentLocation
  property_count: 3
  slug: transfer-search-travel-segment-location
- name: TravelSegment
  property_count: 4
  slug: transfer-search-travel-segment
- name: Vehicle
  property_count: 6
  slug: transfer-search-vehicle
- name: Meta
  property_count: 2
  slug: travel-recommendations-meta
- name: RecommendedLocation
  property_count: 6
  slug: travel-recommendations-recommended-location
- name: response_error
  property_count: 1
  slug: travel-recommendations-response-error
- name: response_recommendedLocation
  property_count: 3
  slug: travel-recommendations-response-recommended-location
- name: Warning
  property_count: 4
  slug: travel-recommendations-warning
- name: Defaults
  property_count: 1
  slug: trip-purpose-prediction-defaults
- name: Error_400
  property_count: 1
  slug: trip-purpose-prediction-error-400
- name: Error_500
  property_count: 1
  slug: trip-purpose-prediction-error-500
- name: Issue
  property_count: 5
  slug: trip-purpose-prediction-issue
- name: Links
  property_count: 3
  slug: trip-purpose-prediction-links
- name: Meta
  property_count: 2
  slug: trip-purpose-prediction-meta
- name: PredictionResultType
  property_count: 0
  slug: trip-purpose-prediction-prediction-result-type
- name: Prediction
  property_count: 2
  slug: trip-purpose-prediction-prediction
- name: Purpose_Prediction
  property_count: 5
  slug: trip-purpose-prediction-purpose-prediction
json_structures:
- name: Airline Code Lookup Airline Structure
  property_count: 5
  slug: airline-code-lookup-airline-structure
- name: Airline Code Lookup Meta Structure
  property_count: 2
  slug: airline-code-lookup-meta-structure
- name: Airline Code Lookup Warning Structure
  property_count: 4
  slug: airline-code-lookup-warning-structure
- name: Airline Routes Locations Structure
  property_count: 8
  slug: airline-routes-locations-structure
- name: Airline Routes Meta Structure
  property_count: 2
  slug: airline-routes-meta-structure
- name: Airline Routes Response Airline Routes Structure
  property_count: 3
  slug: airline-routes-response-airline-routes-structure
- name: Airline Routes Response Error Structure
  property_count: 1
  slug: airline-routes-response-error-structure
- name: Airline Routes Warnings Structure
  property_count: 4
  slug: airline-routes-warnings-structure
- name: Airport City Search Address Structure
  property_count: 6
  slug: airport-city-search-address-structure
- name: Airport City Search Analytics Structure
  property_count: 1
  slug: airport-city-search-analytics-structure
- name: Airport City Search Collection Meta Structure
  property_count: 2
  slug: airport-city-search-collection-meta-structure
- name: Airport City Search Distance Structure
  property_count: 2
  slug: airport-city-search-distance-structure
- name: Airport City Search Error 400 Structure
  property_count: 1
  slug: airport-city-search-error-400-structure
- name: Airport City Search Error 404 Structure
  property_count: 1
  slug: airport-city-search-error-404-structure
- name: Airport City Search Error 500 Structure
  property_count: 1
  slug: airport-city-search-error-500-structure
- name: Airport City Search Geo Code Structure
  property_count: 2
  slug: airport-city-search-geo-code-structure
- name: Airport City Search Issue Structure
  property_count: 5
  slug: airport-city-search-issue-structure
- name: Airport City Search Links Structure
  property_count: 3
  slug: airport-city-search-links-structure
- name: Airport City Search Location Structure
  property_count: 16
  slug: airport-city-search-location-structure
- name: Airport City Search Travelers Structure
  property_count: 1
  slug: airport-city-search-travelers-structure
- name: Airport Nearest Relevant Address Structure
  property_count: 6
  slug: airport-nearest-relevant-address-structure
- name: Airport Nearest Relevant Analytics Structure
  property_count: 2
  slug: airport-nearest-relevant-analytics-structure
- name: Airport Nearest Relevant Collection Meta Structure
  property_count: 2
  slug: airport-nearest-relevant-collection-meta-structure
- name: Airport Nearest Relevant Distance Structure
  property_count: 2
  slug: airport-nearest-relevant-distance-structure
- name: Airport Nearest Relevant Error 400 Structure
  property_count: 1
  slug: airport-nearest-relevant-error-400-structure
- name: Airport Nearest Relevant Error 500 Structure
  property_count: 1
  slug: airport-nearest-relevant-error-500-structure
- name: Airport Nearest Relevant Flights Structure
  property_count: 1
  slug: airport-nearest-relevant-flights-structure
- name: Airport Nearest Relevant Geo Code Structure
  property_count: 2
  slug: airport-nearest-relevant-geo-code-structure
- name: Airport Nearest Relevant Issue Structure
  property_count: 5
  slug: airport-nearest-relevant-issue-structure
- name: Airport Nearest Relevant Location Structure
  property_count: 11
  slug: airport-nearest-relevant-location-structure
- name: Airport Nearest Relevant Travelers Structure
  property_count: 1
  slug: airport-nearest-relevant-travelers-structure
- name: Airport On Time Performance Error 400 Structure
  property_count: 1
  slug: airport-on-time-performance-error-400-structure
- name: Airport On Time Performance Error 500 Structure
  property_count: 1
  slug: airport-on-time-performance-error-500-structure
- name: Airport On Time Performance Issue Structure
  property_count: 5
  slug: airport-on-time-performance-issue-structure
- name: Airport On Time Performance Links Structure
  property_count: 3
  slug: airport-on-time-performance-links-structure
- name: Airport On Time Performance Meta Structure
  property_count: 1
  slug: airport-on-time-performance-meta-structure
- name: Airport On Time Performance On Time Prediction Structure
  property_count: 5
  slug: airport-on-time-performance-on-time-prediction-structure
- name: Airport On Time Performance Prediction Result Type Structure
  property_count: 0
  slug: airport-on-time-performance-prediction-result-type-structure
- name: Airport On Time Performance Prediction Structure
  property_count: 2
  slug: airport-on-time-performance-prediction-structure
- name: Airport Routes Locations Structure
  property_count: 8
  slug: airport-routes-locations-structure
- name: Airport Routes Meta Structure
  property_count: 2
  slug: airport-routes-meta-structure
- name: Airport Routes Response Airport Routes Structure
  property_count: 3
  slug: airport-routes-response-airport-routes-structure
- name: Airport Routes Response Error Structure
  property_count: 1
  slug: airport-routes-response-error-structure
- name: Airport Routes Warnings Structure
  property_count: 4
  slug: airport-routes-warnings-structure
- name: Amadeus Media Hotel List Hotel Search Response Structure
  property_count: 2
  slug: amadeus-media-hotel-list-hotel-search-response-structure
- name: Amadeus Media Hotel List Hotel Structure
  property_count: 0
  slug: amadeus-media-hotel-list-hotel-structure
- name: Authorization Amadeus Oauth2 Token Structure
  property_count: 9
  slug: authorization-amadeus-oauth2-token-structure
- name: Branded Fares Upsell Additional Service Type Structure
  property_count: 0
  slug: branded-fares-upsell-additional-service-type-structure
- name: Branded Fares Upsell Aircraft Entry Structure
  property_count: 0
  slug: branded-fares-upsell-aircraft-entry-structure
- name: Branded Fares Upsell Aircraft Equipment Structure
  property_count: 1
  slug: branded-fares-upsell-aircraft-equipment-structure
- name: Branded Fares Upsell Allotment Details Structure
  property_count: 2
  slug: branded-fares-upsell-allotment-details-structure
- name: Branded Fares Upsell Baggage Allowance Structure
  property_count: 3
  slug: branded-fares-upsell-baggage-allowance-structure
- name: Branded Fares Upsell Carrier Entry Structure
  property_count: 0
  slug: branded-fares-upsell-carrier-entry-structure
- name: Branded Fares Upsell Chargeable Checkd Bags Structure
  property_count: 0
  slug: branded-fares-upsell-chargeable-checkd-bags-structure
- name: Branded Fares Upsell Chargeable Seat Structure
  property_count: 2
  slug: branded-fares-upsell-chargeable-seat-structure
- name: Branded Fares Upsell Co2 Emission Structure
  property_count: 3
  slug: branded-fares-upsell-co2-emission-structure
- name: Branded Fares Upsell Collection Meta Upsell Structure
  property_count: 2
  slug: branded-fares-upsell-collection-meta-upsell-structure
- name: Branded Fares Upsell Currency Entry Structure
  property_count: 0
  slug: branded-fares-upsell-currency-entry-structure
- name: Branded Fares Upsell Dictionaries Structure
  property_count: 4
  slug: branded-fares-upsell-dictionaries-structure
- name: Branded Fares Upsell Error 400 Structure
  property_count: 1
  slug: branded-fares-upsell-error-400-structure
- name: Branded Fares Upsell Error 500 Structure
  property_count: 1
  slug: branded-fares-upsell-error-500-structure
- name: Branded Fares Upsell Extended Price Structure
  property_count: 0
  slug: branded-fares-upsell-extended-price-structure
- name: Branded Fares Upsell Fee Structure
  property_count: 2
  slug: branded-fares-upsell-fee-structure
- name: Branded Fares Upsell Fee Type Structure
  property_count: 0
  slug: branded-fares-upsell-fee-type-structure
- name: Branded Fares Upsell Flight End Point Structure
  property_count: 0
  slug: branded-fares-upsell-flight-end-point-structure
- name: Branded Fares Upsell Flight Offer Source Structure
  property_count: 0
  slug: branded-fares-upsell-flight-offer-source-structure
- name: Branded Fares Upsell Flight Offer Structure
  property_count: 16
  slug: branded-fares-upsell-flight-offer-structure
- name: Branded Fares Upsell Flight Offer Upsell In Structure
  property_count: 3
  slug: branded-fares-upsell-flight-offer-upsell-in-structure
- name: Branded Fares Upsell Flight Segment Structure
  property_count: 8
  slug: branded-fares-upsell-flight-segment-structure
- name: Branded Fares Upsell Flight Stop Structure
  property_count: 0
  slug: branded-fares-upsell-flight-stop-structure
- name: Branded Fares Upsell Issue Structure
  property_count: 5
  slug: branded-fares-upsell-issue-structure
- name: Branded Fares Upsell Location Entry Structure
  property_count: 0
  slug: branded-fares-upsell-location-entry-structure
- name: Branded Fares Upsell Location Value Structure
  property_count: 2
  slug: branded-fares-upsell-location-value-structure
- name: Branded Fares Upsell Operating Flight Structure
  property_count: 1
  slug: branded-fares-upsell-operating-flight-structure
- name: Branded Fares Upsell Original Flight End Point Structure
  property_count: 2
  slug: branded-fares-upsell-original-flight-end-point-structure
- name: Branded Fares Upsell Original Flight Stop Structure
  property_count: 2
  slug: branded-fares-upsell-original-flight-stop-structure
- name: Branded Fares Upsell Payment Brand Structure
  property_count: 0
  slug: branded-fares-upsell-payment-brand-structure
- name: Branded Fares Upsell Payment Structure
  property_count: 3
  slug: branded-fares-upsell-payment-structure
- name: Branded Fares Upsell Price Structure
  property_count: 6
  slug: branded-fares-upsell-price-structure
- name: Branded Fares Upsell Pricing Options Fare Type Structure
  property_count: 0
  slug: branded-fares-upsell-pricing-options-fare-type-structure
- name: Branded Fares Upsell Segment Structure
  property_count: 0
  slug: branded-fares-upsell-segment-structure
- name: Branded Fares Upsell Service Name Structure
  property_count: 0
  slug: branded-fares-upsell-service-name-structure
- name: Branded Fares Upsell Slice Dice Indicator Structure
  property_count: 0
  slug: branded-fares-upsell-slice-dice-indicator-structure
- name: Branded Fares Upsell Tax Structure
  property_count: 2
  slug: branded-fares-upsell-tax-structure
- name: Branded Fares Upsell Travel Class Structure
  property_count: 0
  slug: branded-fares-upsell-travel-class-structure
- name: Branded Fares Upsell Traveler Pricing Fare Option Structure
  property_count: 0
  slug: branded-fares-upsell-traveler-pricing-fare-option-structure
- name: Branded Fares Upsell Traveler Type Structure
  property_count: 0
  slug: branded-fares-upsell-traveler-type-structure
- name: City Search Location Structure
  property_count: 0
  slug: city-search-location-structure
- name: City Search Meta Structure
  property_count: 2
  slug: city-search-meta-structure
- name: City Search Response City Search Structure
  property_count: 4
  slug: city-search-response-city-search-structure
- name: City Search Response Error Structure
  property_count: 1
  slug: city-search-response-error-structure
- name: City Search Warning Structure
  property_count: 4
  slug: city-search-warning-structure
- name: Flight Availabilities Search Aircraft Entry Structure
  property_count: 0
  slug: flight-availabilities-search-aircraft-entry-structure
- name: Flight Availabilities Search Aircraft Equipment Structure
  property_count: 1
  slug: flight-availabilities-search-aircraft-equipment-structure
- name: Flight Availabilities Search Allotment Details Structure
  property_count: 2
  slug: flight-availabilities-search-allotment-details-structure
- name: Flight Availabilities Search Availability Class Structure
  property_count: 4
  slug: flight-availabilities-search-availability-class-structure
- name: Flight Availabilities Search Cabin Restriction Structure
  property_count: 2
  slug: flight-availabilities-search-cabin-restriction-structure
- name: Flight Availabilities Search Carrier Entry Structure
  property_count: 0
  slug: flight-availabilities-search-carrier-entry-structure
- name: Flight Availabilities Search Carrier Restrictions Structure
  property_count: 3
  slug: flight-availabilities-search-carrier-restrictions-structure
- name: Flight Availabilities Search Co2 Emission Structure
  property_count: 3
  slug: flight-availabilities-search-co2-emission-structure
- name: Flight Availabilities Search Collection Meta Avail Search Structure
  property_count: 1
  slug: flight-availabilities-search-collection-meta-avail-search-structure
- name: Flight Availabilities Search Connection Restriction Structure
  property_count: 3
  slug: flight-availabilities-search-connection-restriction-structure
- name: Flight Availabilities Search Currency Entry Structure
  property_count: 0
  slug: flight-availabilities-search-currency-entry-structure
- name: Flight Availabilities Search Date Time Type Structure
  property_count: 2
  slug: flight-availabilities-search-date-time-type-structure
- name: Flight Availabilities Search Dictionaries Structure
  property_count: 4
  slug: flight-availabilities-search-dictionaries-structure
- name: Flight Availabilities Search Error 400 Structure
  property_count: 1
  slug: flight-availabilities-search-error-400-structure
- name: Flight Availabilities Search Error 500 Structure
  property_count: 1
  slug: flight-availabilities-search-error-500-structure
- name: Flight Availabilities Search Extended Origin Destination Light Structure
  property_count: 0
  slug: flight-availabilities-search-extended-origin-destination-light-structure
- name: Flight Availabilities Search Extended Search Criteria Structure
  property_count: 0
  slug: flight-availabilities-search-extended-search-criteria-structure
- name: Flight Availabilities Search Extended Segment Structure
  property_count: 0
  slug: flight-availabilities-search-extended-segment-structure
- name: Flight Availabilities Search Flight Availability Structure
  property_count: 8
  slug: flight-availabilities-search-flight-availability-structure
- name: Flight Availabilities Search Flight End Point Structure
  property_count: 0
  slug: flight-availabilities-search-flight-end-point-structure
- name: Flight Availabilities Search Flight Filters Light Structure
  property_count: 3
  slug: flight-availabilities-search-flight-filters-light-structure
- name: Flight Availabilities Search Flight Offer Source Structure
  property_count: 0
  slug: flight-availabilities-search-flight-offer-source-structure
- name: Flight Availabilities Search Flight Segment Structure
  property_count: 8
  slug: flight-availabilities-search-flight-segment-structure
- name: Flight Availabilities Search Flight Stop Structure
  property_count: 0
  slug: flight-availabilities-search-flight-stop-structure
- name: Flight Availabilities Search Get Flight Availabilities Query Structure
  property_count: 4
  slug: flight-availabilities-search-get-flight-availabilities-query-structure
- name: Flight Availabilities Search Issue Structure
  property_count: 5
  slug: flight-availabilities-search-issue-structure
- name: Flight Availabilities Search Location Entry Structure
  property_count: 0
  slug: flight-availabilities-search-location-entry-structure
- name: Flight Availabilities Search Location Value Structure
  property_count: 2
  slug: flight-availabilities-search-location-value-structure
- name: Flight Availabilities Search Operating Flight Structure
  property_count: 1
  slug: flight-availabilities-search-operating-flight-structure
- name: Flight Availabilities Search Origin Destination Light Structure
  property_count: 5
  slug: flight-availabilities-search-origin-destination-light-structure
- name: Flight Availabilities Search Original Flight End Point Structure
  property_count: 2
  slug: flight-availabilities-search-original-flight-end-point-structure
- name: Flight Availabilities Search Original Flight Stop Structure
  property_count: 2
  slug: flight-availabilities-search-original-flight-stop-structure
- name: Flight Availabilities Search Search Criteria Light Structure
  property_count: 2
  slug: flight-availabilities-search-search-criteria-light-structure
- name: Flight Availabilities Search Segment Structure
  property_count: 0
  slug: flight-availabilities-search-segment-structure
- name: Flight Availabilities Search Tour Allotment Structure
  property_count: 0
  slug: flight-availabilities-search-tour-allotment-structure
- name: Flight Availabilities Search Travel Class Structure
  property_count: 0
  slug: flight-availabilities-search-travel-class-structure
- name: Flight Availabilities Search Traveler Info Structure
  property_count: 3
  slug: flight-availabilities-search-traveler-info-structure
- name: Flight Availabilities Search Traveler Type Structure
  property_count: 0
  slug: flight-availabilities-search-traveler-type-structure
- name: Flight Busiest Traveling Period Air Traffic Structure
  property_count: 3
  slug: flight-busiest-traveling-period-air-traffic-structure
- name: Flight Busiest Traveling Period Analytics Structure
  property_count: 1
  slug: flight-busiest-traveling-period-analytics-structure
- name: Flight Busiest Traveling Period Collection Meta Structure
  property_count: 2
  slug: flight-busiest-traveling-period-collection-meta-structure
- name: Flight Busiest Traveling Period Error 400 Structure
  property_count: 1
  slug: flight-busiest-traveling-period-error-400-structure
- name: Flight Busiest Traveling Period Error 500 Structure
  property_count: 1
  slug: flight-busiest-traveling-period-error-500-structure
- name: Flight Busiest Traveling Period Issue Structure
  property_count: 5
  slug: flight-busiest-traveling-period-issue-structure
- name: Flight Busiest Traveling Period Travelers Structure
  property_count: 1
  slug: flight-busiest-traveling-period-travelers-structure
- name: Flight Cheapest Date Search Currency Dictionary Structure
  property_count: 0
  slug: flight-cheapest-date-search-currency-dictionary-structure
- name: Flight Cheapest Date Search Defaults Structure
  property_count: 5
  slug: flight-cheapest-date-search-defaults-structure
- name: Flight Cheapest Date Search Dictionaries Structure
  property_count: 2
  slug: flight-cheapest-date-search-dictionaries-structure
- name: Flight Cheapest Date Search Error 400 Structure
  property_count: 1
  slug: flight-cheapest-date-search-error-400-structure
- name: Flight Cheapest Date Search Error 404 Structure
  property_count: 1
  slug: flight-cheapest-date-search-error-404-structure
- name: Flight Cheapest Date Search Error 500 Structure
  property_count: 1
  slug: flight-cheapest-date-search-error-500-structure
- name: Flight Cheapest Date Search Flight Date Structure
  property_count: 7
  slug: flight-cheapest-date-search-flight-date-structure
- name: Flight Cheapest Date Search Flight Dates Structure
  property_count: 4
  slug: flight-cheapest-date-search-flight-dates-structure
- name: Flight Cheapest Date Search Issue Structure
  property_count: 5
  slug: flight-cheapest-date-search-issue-structure
- name: Flight Cheapest Date Search Links Structure
  property_count: 1
  slug: flight-cheapest-date-search-links-structure
- name: Flight Cheapest Date Search Location Dictionary Structure
  property_count: 0
  slug: flight-cheapest-date-search-location-dictionary-structure
- name: Flight Cheapest Date Search Location Value Structure
  property_count: 2
  slug: flight-cheapest-date-search-location-value-structure
- name: Flight Cheapest Date Search Meta Structure
  property_count: 3
  slug: flight-cheapest-date-search-meta-structure
- name: Flight Cheapest Date Search Price Structure
  property_count: 1
  slug: flight-cheapest-date-search-price-structure
- name: Flight Checkin Links Checkin Link Structure
  property_count: 5
  slug: flight-checkin-links-checkin-link-structure
- name: Flight Checkin Links Collection Meta Structure
  property_count: 2
  slug: flight-checkin-links-collection-meta-structure
- name: Flight Checkin Links Error 400 Structure
  property_count: 1
  slug: flight-checkin-links-error-400-structure
- name: Flight Checkin Links Error 500 Structure
  property_count: 1
  slug: flight-checkin-links-error-500-structure
- name: Flight Checkin Links Issue Structure
  property_count: 5
  slug: flight-checkin-links-issue-structure
- name: Flight Checkin Links Parameter Structure
  property_count: 3
  slug: flight-checkin-links-parameter-structure
- name: Flight Choice Prediction Additional Service Type Structure
  property_count: 0
  slug: flight-choice-prediction-additional-service-type-structure
- name: Flight Choice Prediction Aircraft Entry Structure
  property_count: 0
  slug: flight-choice-prediction-aircraft-entry-structure
- name: Flight Choice Prediction Aircraft Equipment Structure
  property_count: 2
  slug: flight-choice-prediction-aircraft-equipment-structure
- name: Flight Choice Prediction Baggage Allowance Structure
  property_count: 3
  slug: flight-choice-prediction-baggage-allowance-structure
- name: Flight Choice Prediction Carrier Entry Structure
  property_count: 0
  slug: flight-choice-prediction-carrier-entry-structure
- name: Flight Choice Prediction Co2 Emission Structure
  property_count: 3
  slug: flight-choice-prediction-co2-emission-structure
- name: Flight Choice Prediction Collection Links Structure
  property_count: 6
  slug: flight-choice-prediction-collection-links-structure
- name: Flight Choice Prediction Collection Meta Structure
  property_count: 3
  slug: flight-choice-prediction-collection-meta-structure
- name: Flight Choice Prediction Currency Entry Structure
  property_count: 0
  slug: flight-choice-prediction-currency-entry-structure
- name: Flight Choice Prediction Dictionaries Structure
  property_count: 4
  slug: flight-choice-prediction-dictionaries-structure
- name: Flight Choice Prediction Error 400 Structure
  property_count: 1
  slug: flight-choice-prediction-error-400-structure
- name: Flight Choice Prediction Error 500 Structure
  property_count: 1
  slug: flight-choice-prediction-error-500-structure
- name: Flight Choice Prediction Extended Price Structure
  property_count: 0
  slug: flight-choice-prediction-extended-price-structure
- name: Flight Choice Prediction Fare Rules Structure
  property_count: 2
  slug: flight-choice-prediction-fare-rules-structure
- name: Flight Choice Prediction Fee Structure
  property_count: 2
  slug: flight-choice-prediction-fee-structure
- name: Flight Choice Prediction Fee Type Structure
  property_count: 0
  slug: flight-choice-prediction-fee-type-structure
- name: Flight Choice Prediction Flight End Point Structure
  property_count: 0
  slug: flight-choice-prediction-flight-end-point-structure
- name: Flight Choice Prediction Flight Offer Source Structure
  property_count: 0
  slug: flight-choice-prediction-flight-offer-source-structure
- name: Flight Choice Prediction Flight Offer Structure
  property_count: 17
  slug: flight-choice-prediction-flight-offer-structure
- name: Flight Choice Prediction Flight Offers Search Reply Structure
  property_count: 4
  slug: flight-choice-prediction-flight-offers-search-reply-structure
- name: Flight Choice Prediction Flight Segment Structure
  property_count: 11
  slug: flight-choice-prediction-flight-segment-structure
- name: Flight Choice Prediction Flight Stop Structure
  property_count: 0
  slug: flight-choice-prediction-flight-stop-structure
- name: Flight Choice Prediction Issue Structure
  property_count: 5
  slug: flight-choice-prediction-issue-structure
- name: Flight Choice Prediction Location Entry Structure
  property_count: 0
  slug: flight-choice-prediction-location-entry-structure
- name: Flight Choice Prediction Location Value Structure
  property_count: 2
  slug: flight-choice-prediction-location-value-structure
- name: Flight Choice Prediction Operating Flight Structure
  property_count: 3
  slug: flight-choice-prediction-operating-flight-structure
- name: Flight Choice Prediction Original Flight End Point Structure
  property_count: 2
  slug: flight-choice-prediction-original-flight-end-point-structure
- name: Flight Choice Prediction Original Flight Stop Structure
  property_count: 2
  slug: flight-choice-prediction-original-flight-stop-structure
- name: Flight Choice Prediction Price Structure
  property_count: 5
  slug: flight-choice-prediction-price-structure
- name: Flight Choice Prediction Pricing Options Fare Type Structure
  property_count: 0
  slug: flight-choice-prediction-pricing-options-fare-type-structure
- name: Flight Choice Prediction Segment Structure
  property_count: 0
  slug: flight-choice-prediction-segment-structure
- name: Flight Choice Prediction Service Name Structure
  property_count: 0
  slug: flight-choice-prediction-service-name-structure
- name: Flight Choice Prediction Slice Dice Indicator Structure
  property_count: 0
  slug: flight-choice-prediction-slice-dice-indicator-structure
- name: Flight Choice Prediction Tax Structure
  property_count: 2
  slug: flight-choice-prediction-tax-structure
- name: Flight Choice Prediction Term And Condition Structure
  property_count: 5
  slug: flight-choice-prediction-term-and-condition-structure
- name: Flight Choice Prediction Travel Class Structure
  property_count: 0
  slug: flight-choice-prediction-travel-class-structure
- name: Flight Choice Prediction Traveler Pricing Fare Option Structure
  property_count: 0
  slug: flight-choice-prediction-traveler-pricing-fare-option-structure
- name: Flight Choice Prediction Traveler Type Structure
  property_count: 0
  slug: flight-choice-prediction-traveler-type-structure
- name: Flight Create Orders Additional Service Type Structure
  property_count: 0
  slug: flight-create-orders-additional-service-type-structure
- name: Flight Create Orders Address Structure
  property_count: 6
  slug: flight-create-orders-address-structure
- name: Flight Create Orders Air Travel Document Common Structure
  property_count: 3
  slug: flight-create-orders-air-travel-document-common-structure
- name: Flight Create Orders Air Travel Document Structure
  property_count: 0
  slug: flight-create-orders-air-travel-document-structure
- name: Flight Create Orders Aircraft Entry Structure
  property_count: 0
  slug: flight-create-orders-aircraft-entry-structure
- name: Flight Create Orders Aircraft Equipment Structure
  property_count: 1
  slug: flight-create-orders-aircraft-equipment-structure
- name: Flight Create Orders Airline Remark Structure
  property_count: 6
  slug: flight-create-orders-airline-remark-structure
- name: Flight Create Orders Airline Remark Type Structure
  property_count: 0
  slug: flight-create-orders-airline-remark-type-structure
- name: Flight Create Orders Allotment Details Structure
  property_count: 2
  slug: flight-create-orders-allotment-details-structure
- name: Flight Create Orders Associated Record Common Structure
  property_count: 3
  slug: flight-create-orders-associated-record-common-structure
- name: Flight Create Orders Associated Record Structure
  property_count: 0
  slug: flight-create-orders-associated-record-structure
- name: Flight Create Orders Automated Process Code Structure
  property_count: 0
  slug: flight-create-orders-automated-process-code-structure
- name: Flight Create Orders Automated Process Common Structure
  property_count: 3
  slug: flight-create-orders-automated-process-common-structure
- name: Flight Create Orders Automated Process Structure
  property_count: 0
  slug: flight-create-orders-automated-process-structure
- name: Flight Create Orders B2B Wallet Structure
  property_count: 6
  slug: flight-create-orders-b2b-wallet-structure
- name: Flight Create Orders Baggage Allowance Structure
  property_count: 3
  slug: flight-create-orders-baggage-allowance-structure
- name: Flight Create Orders Base Name Structure
  property_count: 3
  slug: flight-create-orders-base-name-structure
- name: Flight Create Orders Carrier Entry Structure
  property_count: 0
  slug: flight-create-orders-carrier-entry-structure
- name: Flight Create Orders Chargeable Checkd Bags Structure
  property_count: 0
  slug: flight-create-orders-chargeable-checkd-bags-structure
- name: Flight Create Orders Chargeable Seat Structure
  property_count: 2
  slug: flight-create-orders-chargeable-seat-structure
- name: Flight Create Orders Co2 Emission Structure
  property_count: 3
  slug: flight-create-orders-co2-emission-structure
- name: Flight Create Orders Collection Meta Link Structure
  property_count: 2
  slug: flight-create-orders-collection-meta-link-structure
- name: Flight Create Orders Contact Dictionary Structure
  property_count: 4
  slug: flight-create-orders-contact-dictionary-structure
- name: Flight Create Orders Contact Purpose Structure
  property_count: 0
  slug: flight-create-orders-contact-purpose-structure
- name: Flight Create Orders Contact Structure
  property_count: 0
  slug: flight-create-orders-contact-structure
- name: Flight Create Orders Credit Card Brand Structure
  property_count: 0
  slug: flight-create-orders-credit-card-brand-structure
- name: Flight Create Orders Credit Card Common Structure
  property_count: 4
  slug: flight-create-orders-credit-card-common-structure
- name: Flight Create Orders Credit Card Structure
  property_count: 0
  slug: flight-create-orders-credit-card-structure
- name: Flight Create Orders Currency Entry Structure
  property_count: 0
  slug: flight-create-orders-currency-entry-structure
- name: Flight Create Orders Dictionaries Structure
  property_count: 4
  slug: flight-create-orders-dictionaries-structure
- name: Flight Create Orders Discount Structure
  property_count: 5
  slug: flight-create-orders-discount-structure
- name: Flight Create Orders Discount Traveler Type Structure
  property_count: 0
  slug: flight-create-orders-discount-traveler-type-structure
- name: Flight Create Orders Discount Type Structure
  property_count: 0
  slug: flight-create-orders-discount-type-structure
- name: Flight Create Orders Document Structure
  property_count: 7
  slug: flight-create-orders-document-structure
- name: Flight Create Orders Document Type Structure
  property_count: 0
  slug: flight-create-orders-document-type-structure
- name: Flight Create Orders Elementary Price Structure
  property_count: 2
  slug: flight-create-orders-elementary-price-structure
- name: Flight Create Orders Emergency Contact Structure
  property_count: 4
  slug: flight-create-orders-emergency-contact-structure
- name: Flight Create Orders Error 400 Structure
  property_count: 1
  slug: flight-create-orders-error-400-structure
- name: Flight Create Orders Error 500 Structure
  property_count: 1
  slug: flight-create-orders-error-500-structure
- name: Flight Create Orders Extended Price Structure
  property_count: 0
  slug: flight-create-orders-extended-price-structure
- name: Flight Create Orders Fee Structure
  property_count: 2
  slug: flight-create-orders-fee-structure
- name: Flight Create Orders Fee Type Structure
  property_count: 0
  slug: flight-create-orders-fee-type-structure
- name: Flight Create Orders Flight End Point Structure
  property_count: 0
  slug: flight-create-orders-flight-end-point-structure
- name: Flight Create Orders Flight Offer Source Structure
  property_count: 0
  slug: flight-create-orders-flight-offer-source-structure
- name: Flight Create Orders Flight Offer Structure
  property_count: 16
  slug: flight-create-orders-flight-offer-structure
- name: Flight Create Orders Flight Order Structure
  property_count: 14
  slug: flight-create-orders-flight-order-structure
- name: Flight Create Orders Flight Segment Structure
  property_count: 8
  slug: flight-create-orders-flight-segment-structure
- name: Flight Create Orders Flight Stop Structure
  property_count: 0
  slug: flight-create-orders-flight-stop-structure
- name: Flight Create Orders Form Of Identification Structure
  property_count: 5
  slug: flight-create-orders-form-of-identification-structure
- name: Flight Create Orders Form Of Payment Structure
  property_count: 3
  slug: flight-create-orders-form-of-payment-structure
- name: Flight Create Orders General Remark Structure
  property_count: 5
  slug: flight-create-orders-general-remark-structure
- name: Flight Create Orders General Remark Type Structure
  property_count: 0
  slug: flight-create-orders-general-remark-type-structure
- name: Flight Create Orders Identity Document Structure
  property_count: 0
  slug: flight-create-orders-identity-document-structure
- name: Flight Create Orders Issue Structure
  property_count: 5
  slug: flight-create-orders-issue-structure
- name: Flight Create Orders Location Entry Structure
  property_count: 0
  slug: flight-create-orders-location-entry-structure
- name: Flight Create Orders Location Value Structure
  property_count: 2
  slug: flight-create-orders-location-value-structure
- name: Flight Create Orders Loyalty Program Structure
  property_count: 2
  slug: flight-create-orders-loyalty-program-structure
- name: Flight Create Orders Name Structure
  property_count: 0
  slug: flight-create-orders-name-structure
- name: Flight Create Orders Operating Flight Structure
  property_count: 1
  slug: flight-create-orders-operating-flight-structure
- name: Flight Create Orders Original Flight End Point Structure
  property_count: 2
  slug: flight-create-orders-original-flight-end-point-structure
- name: Flight Create Orders Original Flight Stop Structure
  property_count: 2
  slug: flight-create-orders-original-flight-stop-structure
- name: Flight Create Orders Other Method Structure
  property_count: 2
  slug: flight-create-orders-other-method-structure
- name: Flight Create Orders Other Payment Method Structure
  property_count: 0
  slug: flight-create-orders-other-payment-method-structure
- name: Flight Create Orders Phone Device Type Structure
  property_count: 0
  slug: flight-create-orders-phone-device-type-structure
- name: Flight Create Orders Phone Structure
  property_count: 3
  slug: flight-create-orders-phone-structure
- name: Flight Create Orders Price Structure
  property_count: 6
  slug: flight-create-orders-price-structure
- name: Flight Create Orders Pricing Options Fare Type Structure
  property_count: 0
  slug: flight-create-orders-pricing-options-fare-type-structure
- name: Flight Create Orders Remarks Structure
  property_count: 2
  slug: flight-create-orders-remarks-structure
- name: Flight Create Orders Segment Structure
  property_count: 0
  slug: flight-create-orders-segment-structure
- name: Flight Create Orders Service Name Structure
  property_count: 0
  slug: flight-create-orders-service-name-structure
- name: Flight Create Orders Slice Dice Indicator Structure
  property_count: 0
  slug: flight-create-orders-slice-dice-indicator-structure
- name: Flight Create Orders Stakeholder Gender Structure
  property_count: 0
  slug: flight-create-orders-stakeholder-gender-structure
- name: Flight Create Orders Stakeholder Structure
  property_count: 5
  slug: flight-create-orders-stakeholder-structure
- name: Flight Create Orders Tax Structure
  property_count: 2
  slug: flight-create-orders-tax-structure
- name: Flight Create Orders Ticketing Agreement Option Structure
  property_count: 0
  slug: flight-create-orders-ticketing-agreement-option-structure
- name: Flight Create Orders Ticketing Agreement Structure
  property_count: 4
  slug: flight-create-orders-ticketing-agreement-structure
- name: Flight Create Orders Travel Class Structure
  property_count: 0
  slug: flight-create-orders-travel-class-structure
- name: Flight Create Orders Traveler Pricing Fare Option Structure
  property_count: 0
  slug: flight-create-orders-traveler-pricing-fare-option-structure
- name: Flight Create Orders Traveler Structure
  property_count: 0
  slug: flight-create-orders-traveler-structure
- name: Flight Create Orders Traveler Type Structure
  property_count: 0
  slug: flight-create-orders-traveler-type-structure
- name: Flight Create Orders Virtual Credit Card Details Structure
  property_count: 0
  slug: flight-create-orders-virtual-credit-card-details-structure
- name: Flight Delay Prediction Collection Meta Link Structure
  property_count: 2
  slug: flight-delay-prediction-collection-meta-link-structure
- name: Flight Delay Prediction Delay Prediction Structure
  property_count: 5
  slug: flight-delay-prediction-delay-prediction-structure
- name: Flight Delay Prediction Error 400 Structure
  property_count: 1
  slug: flight-delay-prediction-error-400-structure
- name: Flight Delay Prediction Error 500 Structure
  property_count: 1
  slug: flight-delay-prediction-error-500-structure
- name: Flight Delay Prediction Issue Structure
  property_count: 5
  slug: flight-delay-prediction-issue-structure
- name: Flight Delay Prediction Prediction Result Type Structure
  property_count: 0
  slug: flight-delay-prediction-prediction-result-type-structure
- name: Flight Delay Prediction Prediction Structure
  property_count: 2
  slug: flight-delay-prediction-prediction-structure
- name: Flight Inspiration Search Currency Dictionary Structure
  property_count: 0
  slug: flight-inspiration-search-currency-dictionary-structure
- name: Flight Inspiration Search Defaults Structure
  property_count: 5
  slug: flight-inspiration-search-defaults-structure
- name: Flight Inspiration Search Dictionaries Structure
  property_count: 2
  slug: flight-inspiration-search-dictionaries-structure
- name: Flight Inspiration Search Error 400 Structure
  property_count: 1
  slug: flight-inspiration-search-error-400-structure
- name: Flight Inspiration Search Error 404 Structure
  property_count: 1
  slug: flight-inspiration-search-error-404-structure
- name: Flight Inspiration Search Error 500 Structure
  property_count: 1
  slug: flight-inspiration-search-error-500-structure
- name: Flight Inspiration Search Flight Destination Structure
  property_count: 7
  slug: flight-inspiration-search-flight-destination-structure
- name: Flight Inspiration Search Flight Destinations Structure
  property_count: 4
  slug: flight-inspiration-search-flight-destinations-structure
- name: Flight Inspiration Search Issue Structure
  property_count: 5
  slug: flight-inspiration-search-issue-structure
- name: Flight Inspiration Search Links Structure
  property_count: 1
  slug: flight-inspiration-search-links-structure
- name: Flight Inspiration Search Location Dictionary Structure
  property_count: 0
  slug: flight-inspiration-search-location-dictionary-structure
- name: Flight Inspiration Search Location Value Structure
  property_count: 2
  slug: flight-inspiration-search-location-value-structure
- name: Flight Inspiration Search Meta Structure
  property_count: 3
  slug: flight-inspiration-search-meta-structure
- name: Flight Inspiration Search Price Structure
  property_count: 1
  slug: flight-inspiration-search-price-structure
- name: Flight Most Booked Destinations Air Traffic Structure
  property_count: 4
  slug: flight-most-booked-destinations-air-traffic-structure
- name: Flight Most Booked Destinations Analytics Structure
  property_count: 2
  slug: flight-most-booked-destinations-analytics-structure
- name: Flight Most Booked Destinations Collection Meta Structure
  property_count: 2
  slug: flight-most-booked-destinations-collection-meta-structure
- name: Flight Most Booked Destinations Error 400 Structure
  property_count: 1
  slug: flight-most-booked-destinations-error-400-structure
- name: Flight Most Booked Destinations Error 500 Structure
  property_count: 1
  slug: flight-most-booked-destinations-error-500-structure
- name: Flight Most Booked Destinations Flights Structure
  property_count: 1
  slug: flight-most-booked-destinations-flights-structure
- name: Flight Most Booked Destinations Issue Structure
  property_count: 5
  slug: flight-most-booked-destinations-issue-structure
- name: Flight Most Booked Destinations Travelers Structure
  property_count: 1
  slug: flight-most-booked-destinations-travelers-structure
- name: Flight Most Traveled Destinations Air Traffic Structure
  property_count: 4
  slug: flight-most-traveled-destinations-air-traffic-structure
- name: Flight Most Traveled Destinations Analytics Structure
  property_count: 2
  slug: flight-most-traveled-destinations-analytics-structure
- name: Flight Most Traveled Destinations Collection Meta Structure
  property_count: 2
  slug: flight-most-traveled-destinations-collection-meta-structure
- name: Flight Most Traveled Destinations Error 400 Structure
  property_count: 1
  slug: flight-most-traveled-destinations-error-400-structure
- name: Flight Most Traveled Destinations Error 500 Structure
  property_count: 1
  slug: flight-most-traveled-destinations-error-500-structure
- name: Flight Most Traveled Destinations Flights Structure
  property_count: 1
  slug: flight-most-traveled-destinations-flights-structure
- name: Flight Most Traveled Destinations Issue Structure
  property_count: 5
  slug: flight-most-traveled-destinations-issue-structure
- name: Flight Most Traveled Destinations Travelers Structure
  property_count: 1
  slug: flight-most-traveled-destinations-travelers-structure
- name: Flight Offers Price Additional Service Type Structure
  property_count: 0
  slug: flight-offers-price-additional-service-type-structure
- name: Flight Offers Price Address Structure
  property_count: 6
  slug: flight-offers-price-address-structure
- name: Flight Offers Price Aircraft Entry Structure
  property_count: 0
  slug: flight-offers-price-aircraft-entry-structure
- name: Flight Offers Price Aircraft Equipment Structure
  property_count: 1
  slug: flight-offers-price-aircraft-equipment-structure
- name: Flight Offers Price Allotment Details Structure
  property_count: 2
  slug: flight-offers-price-allotment-details-structure
- name: Flight Offers Price Baggage Allowance Structure
  property_count: 3
  slug: flight-offers-price-baggage-allowance-structure
- name: Flight Offers Price Bags Structure
  property_count: 0
  slug: flight-offers-price-bags-structure
- name: Flight Offers Price Base Name Structure
  property_count: 3
  slug: flight-offers-price-base-name-structure
- name: Flight Offers Price Carrier Entry Structure
  property_count: 0
  slug: flight-offers-price-carrier-entry-structure
- name: Flight Offers Price Chargeable Checkd Bags Structure
  property_count: 0
  slug: flight-offers-price-chargeable-checkd-bags-structure
- name: Flight Offers Price Chargeable Seat Structure
  property_count: 2
  slug: flight-offers-price-chargeable-seat-structure
- name: Flight Offers Price Co2 Emission Structure
  property_count: 3
  slug: flight-offers-price-co2-emission-structure
- name: Flight Offers Price Contact Dictionary Structure
  property_count: 4
  slug: flight-offers-price-contact-dictionary-structure
- name: Flight Offers Price Contact Purpose Structure
  property_count: 0
  slug: flight-offers-price-contact-purpose-structure
- name: Flight Offers Price Contact Structure
  property_count: 0
  slug: flight-offers-price-contact-structure
- name: Flight Offers Price Credit Card Fee Structure
  property_count: 4
  slug: flight-offers-price-credit-card-fee-structure
- name: Flight Offers Price Currency Entry Structure
  property_count: 0
  slug: flight-offers-price-currency-entry-structure
- name: Flight Offers Price Detailed Fare Rules Structure
  property_count: 4
  slug: flight-offers-price-detailed-fare-rules-structure
- name: Flight Offers Price Dictionaries Structure
  property_count: 4
  slug: flight-offers-price-dictionaries-structure
- name: Flight Offers Price Discount Structure
  property_count: 5
  slug: flight-offers-price-discount-structure
- name: Flight Offers Price Discount Traveler Type Structure
  property_count: 0
  slug: flight-offers-price-discount-traveler-type-structure
- name: Flight Offers Price Discount Type Structure
  property_count: 0
  slug: flight-offers-price-discount-type-structure
- name: Flight Offers Price Document Structure
  property_count: 7
  slug: flight-offers-price-document-structure
- name: Flight Offers Price Document Type Structure
  property_count: 0
  slug: flight-offers-price-document-type-structure
- name: Flight Offers Price Elementary Price Structure
  property_count: 2
  slug: flight-offers-price-elementary-price-structure
- name: Flight Offers Price Emergency Contact Structure
  property_count: 4
  slug: flight-offers-price-emergency-contact-structure
- name: Flight Offers Price Error 400 Structure
  property_count: 1
  slug: flight-offers-price-error-400-structure
- name: Flight Offers Price Error 500 Structure
  property_count: 1
  slug: flight-offers-price-error-500-structure
- name: Flight Offers Price Extended Price Structure
  property_count: 0
  slug: flight-offers-price-extended-price-structure
- name: Flight Offers Price Fare Rules Structure
  property_count: 2
  slug: flight-offers-price-fare-rules-structure
- name: Flight Offers Price Fee Structure
  property_count: 2
  slug: flight-offers-price-fee-structure
- name: Flight Offers Price Fee Type Structure
  property_count: 0
  slug: flight-offers-price-fee-type-structure
- name: Flight Offers Price Flight End Point Structure
  property_count: 0
  slug: flight-offers-price-flight-end-point-structure
- name: Flight Offers Price Flight Offer Pricing In Structure
  property_count: 4
  slug: flight-offers-price-flight-offer-pricing-in-structure
- name: Flight Offers Price Flight Offer Pricing Out Structure
  property_count: 3
  slug: flight-offers-price-flight-offer-pricing-out-structure
- name: Flight Offers Price Flight Offer Source Structure
  property_count: 0
  slug: flight-offers-price-flight-offer-source-structure
- name: Flight Offers Price Flight Offer Structure
  property_count: 16
  slug: flight-offers-price-flight-offer-structure
- name: Flight Offers Price Flight Segment Structure
  property_count: 8
  slug: flight-offers-price-flight-segment-structure
- name: Flight Offers Price Flight Stop Structure
  property_count: 0
  slug: flight-offers-price-flight-stop-structure
- name: Flight Offers Price Identity Document Structure
  property_count: 0
  slug: flight-offers-price-identity-document-structure
- name: Flight Offers Price Issue Structure
  property_count: 5
  slug: flight-offers-price-issue-structure
- name: Flight Offers Price Location Entry Structure
  property_count: 0
  slug: flight-offers-price-location-entry-structure
- name: Flight Offers Price Location Value Structure
  property_count: 2
  slug: flight-offers-price-location-value-structure
- name: Flight Offers Price Loyalty Program Structure
  property_count: 2
  slug: flight-offers-price-loyalty-program-structure
- name: Flight Offers Price Name Structure
  property_count: 0
  slug: flight-offers-price-name-structure
- name: Flight Offers Price Operating Flight Structure
  property_count: 1
  slug: flight-offers-price-operating-flight-structure
- name: Flight Offers Price Original Flight End Point Structure
  property_count: 2
  slug: flight-offers-price-original-flight-end-point-structure
- name: Flight Offers Price Original Flight Stop Structure
  property_count: 2
  slug: flight-offers-price-original-flight-stop-structure
- name: Flight Offers Price Other Services Structure
  property_count: 6
  slug: flight-offers-price-other-services-structure
- name: Flight Offers Price Payment Brand Structure
  property_count: 0
  slug: flight-offers-price-payment-brand-structure
- name: Flight Offers Price Phone Device Type Structure
  property_count: 0
  slug: flight-offers-price-phone-device-type-structure
- name: Flight Offers Price Phone Structure
  property_count: 3
  slug: flight-offers-price-phone-structure
- name: Flight Offers Price Price Structure
  property_count: 6
  slug: flight-offers-price-price-structure
- name: Flight Offers Price Pricing Options Fare Type Structure
  property_count: 0
  slug: flight-offers-price-pricing-options-fare-type-structure
- name: Flight Offers Price Segment Structure
  property_count: 0
  slug: flight-offers-price-segment-structure
- name: Flight Offers Price Service Name Structure
  property_count: 0
  slug: flight-offers-price-service-name-structure
- name: Flight Offers Price Slice Dice Indicator Structure
  property_count: 0
  slug: flight-offers-price-slice-dice-indicator-structure
- name: Flight Offers Price Stakeholder Gender Structure
  property_count: 0
  slug: flight-offers-price-stakeholder-gender-structure
- name: Flight Offers Price Stakeholder Structure
  property_count: 5
  slug: flight-offers-price-stakeholder-structure
- name: Flight Offers Price Tax Structure
  property_count: 2
  slug: flight-offers-price-tax-structure
- name: Flight Offers Price Term And Condition Structure
  property_count: 5
  slug: flight-offers-price-term-and-condition-structure
- name: Flight Offers Price Travel Class Structure
  property_count: 0
  slug: flight-offers-price-travel-class-structure
- name: Flight Offers Price Traveler Pricing Fare Option Structure
  property_count: 0
  slug: flight-offers-price-traveler-pricing-fare-option-structure
- name: Flight Offers Price Traveler Structure
  property_count: 0
  slug: flight-offers-price-traveler-structure
- name: Flight Offers Price Traveler Type Structure
  property_count: 0
  slug: flight-offers-price-traveler-type-structure
- name: Flight Offers Search Additional Service Type Structure
  property_count: 0
  slug: flight-offers-search-additional-service-type-structure
- name: Flight Offers Search Aircraft Entry Structure
  property_count: 0
  slug: flight-offers-search-aircraft-entry-structure
- name: Flight Offers Search Aircraft Equipment Structure
  property_count: 1
  slug: flight-offers-search-aircraft-equipment-structure
- name: Flight Offers Search Allotment Details Structure
  property_count: 2
  slug: flight-offers-search-allotment-details-structure
- name: Flight Offers Search Baggage Allowance Structure
  property_count: 3
  slug: flight-offers-search-baggage-allowance-structure
- name: Flight Offers Search Cabin Restriction Structure
  property_count: 2
  slug: flight-offers-search-cabin-restriction-structure
- name: Flight Offers Search Carrier Entry Structure
  property_count: 0
  slug: flight-offers-search-carrier-entry-structure
- name: Flight Offers Search Carrier Restrictions Structure
  property_count: 3
  slug: flight-offers-search-carrier-restrictions-structure
- name: Flight Offers Search Chargeable Checkd Bags Structure
  property_count: 0
  slug: flight-offers-search-chargeable-checkd-bags-structure
- name: Flight Offers Search Chargeable Seat Structure
  property_count: 2
  slug: flight-offers-search-chargeable-seat-structure
- name: Flight Offers Search Co2 Emission Structure
  property_count: 3
  slug: flight-offers-search-co2-emission-structure
- name: Flight Offers Search Collection Meta Link Structure
  property_count: 2
  slug: flight-offers-search-collection-meta-link-structure
- name: Flight Offers Search Collection Meta Structure
  property_count: 2
  slug: flight-offers-search-collection-meta-structure
- name: Flight Offers Search Connection Restriction Structure
  property_count: 4
  slug: flight-offers-search-connection-restriction-structure
- name: Flight Offers Search Coverage Structure
  property_count: 0
  slug: flight-offers-search-coverage-structure
- name: Flight Offers Search Currency Entry Structure
  property_count: 0
  slug: flight-offers-search-currency-entry-structure
- name: Flight Offers Search Date Time Range Structure
  property_count: 0
  slug: flight-offers-search-date-time-range-structure
- name: Flight Offers Search Date Time Type Structure
  property_count: 2
  slug: flight-offers-search-date-time-type-structure
- name: Flight Offers Search Dictionaries Structure
  property_count: 4
  slug: flight-offers-search-dictionaries-structure
- name: Flight Offers Search Error 400 Structure
  property_count: 1
  slug: flight-offers-search-error-400-structure
- name: Flight Offers Search Error 500 Structure
  property_count: 1
  slug: flight-offers-search-error-500-structure
- name: Flight Offers Search Extended Cabin Restriction Structure
  property_count: 0
  slug: flight-offers-search-extended-cabin-restriction-structure
- name: Flight Offers Search Extended Price Structure
  property_count: 0
  slug: flight-offers-search-extended-price-structure
- name: Flight Offers Search Extended Pricing Options Structure
  property_count: 4
  slug: flight-offers-search-extended-pricing-options-structure
- name: Flight Offers Search Extended Traveler Info Structure
  property_count: 0
  slug: flight-offers-search-extended-traveler-info-structure
- name: Flight Offers Search Fee Structure
  property_count: 2
  slug: flight-offers-search-fee-structure
- name: Flight Offers Search Fee Type Structure
  property_count: 0
  slug: flight-offers-search-fee-type-structure
- name: Flight Offers Search Flight End Point Structure
  property_count: 0
  slug: flight-offers-search-flight-end-point-structure
- name: Flight Offers Search Flight Filters Structure
  property_count: 9
  slug: flight-offers-search-flight-filters-structure
- name: Flight Offers Search Flight Offer Source Structure
  property_count: 0
  slug: flight-offers-search-flight-offer-source-structure
- name: Flight Offers Search Flight Offer Structure
  property_count: 16
  slug: flight-offers-search-flight-offer-structure
- name: Flight Offers Search Flight Segment Structure
  property_count: 8
  slug: flight-offers-search-flight-segment-structure
- name: Flight Offers Search Flight Stop Structure
  property_count: 0
  slug: flight-offers-search-flight-stop-structure
- name: Flight Offers Search Get Flight Offers Query Structure
  property_count: 5
  slug: flight-offers-search-get-flight-offers-query-structure
- name: Flight Offers Search Issue Structure
  property_count: 5
  slug: flight-offers-search-issue-structure
- name: Flight Offers Search Location Entry Structure
  property_count: 0
  slug: flight-offers-search-location-entry-structure
- name: Flight Offers Search Location Value Structure
  property_count: 2
  slug: flight-offers-search-location-value-structure
- name: Flight Offers Search Operating Flight Structure
  property_count: 1
  slug: flight-offers-search-operating-flight-structure
- name: Flight Offers Search Origin Destination Light Structure
  property_count: 5
  slug: flight-offers-search-origin-destination-light-structure
- name: Flight Offers Search Origin Destination Structure
  property_count: 0
  slug: flight-offers-search-origin-destination-structure
- name: Flight Offers Search Original Flight End Point Structure
  property_count: 2
  slug: flight-offers-search-original-flight-end-point-structure
- name: Flight Offers Search Original Flight Stop Structure
  property_count: 2
  slug: flight-offers-search-original-flight-stop-structure
- name: Flight Offers Search Price Structure
  property_count: 6
  slug: flight-offers-search-price-structure
- name: Flight Offers Search Pricing Options Fare Type Structure
  property_count: 0
  slug: flight-offers-search-pricing-options-fare-type-structure
- name: Flight Offers Search Search Criteria Structure
  property_count: 9
  slug: flight-offers-search-search-criteria-structure
- name: Flight Offers Search Segment Structure
  property_count: 0
  slug: flight-offers-search-segment-structure
- name: Flight Offers Search Service Name Structure
  property_count: 0
  slug: flight-offers-search-service-name-structure
- name: Flight Offers Search Slice Dice Indicator Structure
  property_count: 0
  slug: flight-offers-search-slice-dice-indicator-structure
- name: Flight Offers Search Tax Structure
  property_count: 2
  slug: flight-offers-search-tax-structure
- name: Flight Offers Search Travel Class Structure
  property_count: 0
  slug: flight-offers-search-travel-class-structure
- name: Flight Offers Search Traveler Info Structure
  property_count: 3
  slug: flight-offers-search-traveler-info-structure
- name: Flight Offers Search Traveler Pricing Fare Option Structure
  property_count: 0
  slug: flight-offers-search-traveler-pricing-fare-option-structure
- name: Flight Offers Search Traveler Type Structure
  property_count: 0
  slug: flight-offers-search-traveler-type-structure
- name: Flight Order Management Additional Service Type Structure
  property_count: 0
  slug: flight-order-management-additional-service-type-structure
- name: Flight Order Management Address Structure
  property_count: 6
  slug: flight-order-management-address-structure
- name: Flight Order Management Air Travel Document Common Structure
  property_count: 3
  slug: flight-order-management-air-travel-document-common-structure
- name: Flight Order Management Air Travel Document Structure
  property_count: 0
  slug: flight-order-management-air-travel-document-structure
- name: Flight Order Management Aircraft Entry Structure
  property_count: 0
  slug: flight-order-management-aircraft-entry-structure
- name: Flight Order Management Aircraft Equipment Structure
  property_count: 1
  slug: flight-order-management-aircraft-equipment-structure
- name: Flight Order Management Airline Remark Structure
  property_count: 6
  slug: flight-order-management-airline-remark-structure
- name: Flight Order Management Airline Remark Type Structure
  property_count: 0
  slug: flight-order-management-airline-remark-type-structure
- name: Flight Order Management Allotment Details Structure
  property_count: 2
  slug: flight-order-management-allotment-details-structure
- name: Flight Order Management Associated Record Common Structure
  property_count: 3
  slug: flight-order-management-associated-record-common-structure
- name: Flight Order Management Associated Record Structure
  property_count: 0
  slug: flight-order-management-associated-record-structure
- name: Flight Order Management Automated Process Code Structure
  property_count: 0
  slug: flight-order-management-automated-process-code-structure
- name: Flight Order Management Automated Process Common Structure
  property_count: 3
  slug: flight-order-management-automated-process-common-structure
- name: Flight Order Management Automated Process Structure
  property_count: 0
  slug: flight-order-management-automated-process-structure
- name: Flight Order Management B2B Wallet Structure
  property_count: 6
  slug: flight-order-management-b2b-wallet-structure
- name: Flight Order Management Baggage Allowance Structure
  property_count: 3
  slug: flight-order-management-baggage-allowance-structure
- name: Flight Order Management Base Name Structure
  property_count: 3
  slug: flight-order-management-base-name-structure
- name: Flight Order Management Carrier Entry Structure
  property_count: 0
  slug: flight-order-management-carrier-entry-structure
- name: Flight Order Management Chargeable Checkd Bags Structure
  property_count: 0
  slug: flight-order-management-chargeable-checkd-bags-structure
- name: Flight Order Management Chargeable Seat Structure
  property_count: 2
  slug: flight-order-management-chargeable-seat-structure
- name: Flight Order Management Co2 Emission Structure
  property_count: 3
  slug: flight-order-management-co2-emission-structure
- name: Flight Order Management Collection Meta Link Structure
  property_count: 2
  slug: flight-order-management-collection-meta-link-structure
- name: Flight Order Management Contact Dictionary Structure
  property_count: 4
  slug: flight-order-management-contact-dictionary-structure
- name: Flight Order Management Contact Purpose Structure
  property_count: 0
  slug: flight-order-management-contact-purpose-structure
- name: Flight Order Management Contact Structure
  property_count: 0
  slug: flight-order-management-contact-structure
- name: Flight Order Management Credit Card Brand Structure
  property_count: 0
  slug: flight-order-management-credit-card-brand-structure
- name: Flight Order Management Credit Card Common Structure
  property_count: 4
  slug: flight-order-management-credit-card-common-structure
- name: Flight Order Management Credit Card Structure
  property_count: 0
  slug: flight-order-management-credit-card-structure
- name: Flight Order Management Currency Entry Structure
  property_count: 0
  slug: flight-order-management-currency-entry-structure
- name: Flight Order Management Dictionaries Structure
  property_count: 4
  slug: flight-order-management-dictionaries-structure
- name: Flight Order Management Discount Structure
  property_count: 5
  slug: flight-order-management-discount-structure
- name: Flight Order Management Discount Traveler Type Structure
  property_count: 0
  slug: flight-order-management-discount-traveler-type-structure
- name: Flight Order Management Discount Type Structure
  property_count: 0
  slug: flight-order-management-discount-type-structure
- name: Flight Order Management Document Structure
  property_count: 7
  slug: flight-order-management-document-structure
- name: Flight Order Management Document Type Structure
  property_count: 0
  slug: flight-order-management-document-type-structure
- name: Flight Order Management Elementary Price Structure
  property_count: 2
  slug: flight-order-management-elementary-price-structure
- name: Flight Order Management Emergency Contact Structure
  property_count: 4
  slug: flight-order-management-emergency-contact-structure
- name: Flight Order Management Error 400 Structure
  property_count: 1
  slug: flight-order-management-error-400-structure
- name: Flight Order Management Error 404 Structure
  property_count: 1
  slug: flight-order-management-error-404-structure
- name: Flight Order Management Error 500 Structure
  property_count: 1
  slug: flight-order-management-error-500-structure
- name: Flight Order Management Extended Price Structure
  property_count: 0
  slug: flight-order-management-extended-price-structure
- name: Flight Order Management Fee Structure
  property_count: 2
  slug: flight-order-management-fee-structure
- name: Flight Order Management Fee Type Structure
  property_count: 0
  slug: flight-order-management-fee-type-structure
- name: Flight Order Management Flight End Point Structure
  property_count: 0
  slug: flight-order-management-flight-end-point-structure
- name: Flight Order Management Flight Offer Source Structure
  property_count: 0
  slug: flight-order-management-flight-offer-source-structure
- name: Flight Order Management Flight Offer Structure
  property_count: 16
  slug: flight-order-management-flight-offer-structure
- name: Flight Order Management Flight Order Structure
  property_count: 14
  slug: flight-order-management-flight-order-structure
- name: Flight Order Management Flight Segment Structure
  property_count: 11
  slug: flight-order-management-flight-segment-structure
- name: Flight Order Management Flight Stop Structure
  property_count: 0
  slug: flight-order-management-flight-stop-structure
- name: Flight Order Management Form Of Identification Structure
  property_count: 5
  slug: flight-order-management-form-of-identification-structure
- name: Flight Order Management Form Of Payment Structure
  property_count: 3
  slug: flight-order-management-form-of-payment-structure
- name: Flight Order Management General Remark Structure
  property_count: 5
  slug: flight-order-management-general-remark-structure
- name: Flight Order Management General Remark Type Structure
  property_count: 0
  slug: flight-order-management-general-remark-type-structure
- name: Flight Order Management Identity Document Structure
  property_count: 0
  slug: flight-order-management-identity-document-structure
- name: Flight Order Management Issue Structure
  property_count: 5
  slug: flight-order-management-issue-structure
- name: Flight Order Management Location Entry Structure
  property_count: 0
  slug: flight-order-management-location-entry-structure
- name: Flight Order Management Location Value Structure
  property_count: 2
  slug: flight-order-management-location-value-structure
- name: Flight Order Management Loyalty Program Structure
  property_count: 2
  slug: flight-order-management-loyalty-program-structure
- name: Flight Order Management Name Structure
  property_count: 0
  slug: flight-order-management-name-structure
- name: Flight Order Management Operating Flight Structure
  property_count: 1
  slug: flight-order-management-operating-flight-structure
- name: Flight Order Management Original Flight End Point Structure
  property_count: 2
  slug: flight-order-management-original-flight-end-point-structure
- name: Flight Order Management Original Flight Stop Structure
  property_count: 2
  slug: flight-order-management-original-flight-stop-structure
- name: Flight Order Management Other Method Structure
  property_count: 2
  slug: flight-order-management-other-method-structure
- name: Flight Order Management Other Payment Method Structure
  property_count: 0
  slug: flight-order-management-other-payment-method-structure
- name: Flight Order Management Phone Device Type Structure
  property_count: 0
  slug: flight-order-management-phone-device-type-structure
- name: Flight Order Management Phone Structure
  property_count: 3
  slug: flight-order-management-phone-structure
- name: Flight Order Management Price Structure
  property_count: 6
  slug: flight-order-management-price-structure
- name: Flight Order Management Pricing Options Fare Type Structure
  property_count: 0
  slug: flight-order-management-pricing-options-fare-type-structure
- name: Flight Order Management Remarks Structure
  property_count: 2
  slug: flight-order-management-remarks-structure
- name: Flight Order Management Segment Structure
  property_count: 0
  slug: flight-order-management-segment-structure
- name: Flight Order Management Service Name Structure
  property_count: 0
  slug: flight-order-management-service-name-structure
- name: Flight Order Management Slice Dice Indicator Structure
  property_count: 0
  slug: flight-order-management-slice-dice-indicator-structure
- name: Flight Order Management Stakeholder Gender Structure
  property_count: 0
  slug: flight-order-management-stakeholder-gender-structure
- name: Flight Order Management Stakeholder Structure
  property_count: 5
  slug: flight-order-management-stakeholder-structure
- name: Flight Order Management Tax Structure
  property_count: 2
  slug: flight-order-management-tax-structure
- name: Flight Order Management Ticketing Agreement Option Structure
  property_count: 0
  slug: flight-order-management-ticketing-agreement-option-structure
- name: Flight Order Management Ticketing Agreement Structure
  property_count: 4
  slug: flight-order-management-ticketing-agreement-structure
- name: Flight Order Management Travel Class Structure
  property_count: 0
  slug: flight-order-management-travel-class-structure
- name: Flight Order Management Traveler Pricing Fare Option Structure
  property_count: 0
  slug: flight-order-management-traveler-pricing-fare-option-structure
- name: Flight Order Management Traveler Structure
  property_count: 0
  slug: flight-order-management-traveler-structure
- name: Flight Order Management Traveler Type Structure
  property_count: 0
  slug: flight-order-management-traveler-type-structure
- name: Flight Order Management Virtual Credit Card Details Structure
  property_count: 0
  slug: flight-order-management-virtual-credit-card-details-structure
- name: Flight Price Analysis Error 400 Structure
  property_count: 1
  slug: flight-price-analysis-error-400-structure
- name: Flight Price Analysis Error 500 Structure
  property_count: 1
  slug: flight-price-analysis-error-500-structure
- name: Flight Price Analysis Itinerary Price Metric Structure
  property_count: 8
  slug: flight-price-analysis-itinerary-price-metric-structure
- name: Flight Price Analysis Warning Structure
  property_count: 4
  slug: flight-price-analysis-warning-structure
- name: Hotel Booking Address Structure
  property_count: 5
  slug: hotel-booking-address-structure
- name: Hotel Booking Arrival Flight Details Structure
  property_count: 4
  slug: hotel-booking-arrival-flight-details-structure
- name: Hotel Booking Create Hotel Booking Structure
  property_count: 4
  slug: hotel-booking-create-hotel-booking-structure
- name: Hotel Booking Guest Structure
  property_count: 7
  slug: hotel-booking-guest-structure
- name: Hotel Booking Guests Structure
  property_count: 2
  slug: hotel-booking-guests-structure
- name: Hotel Booking Hotel Booking Structure
  property_count: 10
  slug: hotel-booking-hotel-booking-structure
- name: Hotel Booking Hotel Contact Structure
  property_count: 3
  slug: hotel-booking-hotel-contact-structure
- name: Hotel Booking Hotel Offer Structure
  property_count: 0
  slug: hotel-booking-hotel-offer-structure
- name: Hotel Booking Hotel Order Structure
  property_count: 6
  slug: hotel-booking-hotel-order-structure
- name: Hotel Booking Hotel Product Deposit Policy Structure
  property_count: 4
  slug: hotel-booking-hotel-product-deposit-policy-structure
- name: Hotel Booking Hotel Product Payment Policy Structure
  property_count: 2
  slug: hotel-booking-hotel-product-payment-policy-structure
- name: Hotel Booking Hotel Product Structure
  property_count: 11
  slug: hotel-booking-hotel-product-structure
- name: Hotel Booking Payment Input Structure
  property_count: 3
  slug: hotel-booking-payment-input-structure
- name: Hotel Booking Payment Output Structure
  property_count: 5
  slug: hotel-booking-payment-output-structure
- name: Hotel Booking Price Structure
  property_count: 5
  slug: hotel-booking-price-structure
- name: Hotel Booking Qualified Free Text Structure
  property_count: 2
  slug: hotel-booking-qualified-free-text-structure
- name: Hotel Booking Room Association Structure
  property_count: 3
  slug: hotel-booking-room-association-structure
- name: Hotel Booking V1 Associated Record Structure
  property_count: 2
  slug: hotel-booking-v1-associated-record-structure
- name: Hotel Booking V1 Contact Structure
  property_count: 2
  slug: hotel-booking-v1-contact-structure
- name: Hotel Booking V1 Hotel Booking Light Structure
  property_count: 5
  slug: hotel-booking-v1-hotel-booking-light-structure
- name: Hotel Booking V1 Name Structure
  property_count: 3
  slug: hotel-booking-v1-name-structure
- name: Hotel Booking V1 Payment Structure
  property_count: 3
  slug: hotel-booking-v1-payment-structure
- name: Hotel Booking V1 Stakeholder Structure
  property_count: 4
  slug: hotel-booking-v1-stakeholder-structure
- name: Hotel Booking V1 Warning Structure
  property_count: 3
  slug: hotel-booking-v1-warning-structure
- name: Hotel Booking Warning Structure
  property_count: 7
  slug: hotel-booking-warning-structure
- name: Hotel Content Hotel Content Response Structure
  property_count: 2
  slug: hotel-content-hotel-content-response-structure
- name: Hotel Content Hotel Content Structure
  property_count: 11
  slug: hotel-content-hotel-content-structure
- name: Hotel Content Hotel Media Response Structure
  property_count: 2
  slug: hotel-content-hotel-media-response-structure
- name: Hotel List Error 400 Structure
  property_count: 1
  slug: hotel-list-error-400-structure
- name: Hotel List Error 404 Structure
  property_count: 1
  slug: hotel-list-error-404-structure
- name: Hotel List Error 500 Structure
  property_count: 1
  slug: hotel-list-error-500-structure
- name: Hotel List Hotel Search Response Structure
  property_count: 2
  slug: hotel-list-hotel-search-response-structure
- name: Hotel List Hotel Structure
  property_count: 0
  slug: hotel-list-hotel-structure
- name: Hotel List Meta Structure
  property_count: 3
  slug: hotel-list-meta-structure
- name: Hotel Ratings Collection Links Structure
  property_count: 6
  slug: hotel-ratings-collection-links-structure
- name: Hotel Ratings Collection Meta Structure
  property_count: 2
  slug: hotel-ratings-collection-meta-structure
- name: Hotel Ratings Error Source Structure
  property_count: 3
  slug: hotel-ratings-error-source-structure
- name: Hotel Ratings Error400 Structure
  property_count: 1
  slug: hotel-ratings-error400-structure
- name: Hotel Ratings Error401 Structure
  property_count: 1
  slug: hotel-ratings-error401-structure
- name: Hotel Ratings Error500 Structure
  property_count: 1
  slug: hotel-ratings-error500-structure
- name: Hotel Ratings Hotel Sentiment Structure
  property_count: 6
  slug: hotel-ratings-hotel-sentiment-structure
- name: Hotel Ratings Score Structure
  property_count: 0
  slug: hotel-ratings-score-structure
- name: Hotel Ratings Warning Not Found Structure
  property_count: 0
  slug: hotel-ratings-warning-not-found-structure
- name: Hotel Ratings Warning Structure
  property_count: 5
  slug: hotel-ratings-warning-structure
- name: Hotel Search Board Type Structure
  property_count: 0
  slug: hotel-search-board-type-structure
- name: Hotel Search Cancellation Type Structure
  property_count: 0
  slug: hotel-search-cancellation-type-structure
- name: Hotel Search Error Source Structure
  property_count: 3
  slug: hotel-search-error-source-structure
- name: Hotel Search Hotel Offer Structure
  property_count: 16
  slug: hotel-search-hotel-offer-structure
- name: Hotel Search Hotel Offers Structure
  property_count: 5
  slug: hotel-search-hotel-offers-structure
- name: Hotel Search Hotel Product Cancellation Policy Structure
  property_count: 6
  slug: hotel-search-hotel-product-cancellation-policy-structure
- name: Hotel Search Hotel Product Check In Out Policy Structure
  property_count: 4
  slug: hotel-search-hotel-product-check-in-out-policy-structure
- name: Hotel Search Hotel Product Commission Structure
  property_count: 3
  slug: hotel-search-hotel-product-commission-structure
- name: Hotel Search Hotel Product Deposit Policy Structure
  property_count: 4
  slug: hotel-search-hotel-product-deposit-policy-structure
- name: Hotel Search Hotel Product Estimated Room Type Structure
  property_count: 3
  slug: hotel-search-hotel-product-estimated-room-type-structure
- name: Hotel Search Hotel Product Guarantee Policy Structure
  property_count: 2
  slug: hotel-search-hotel-product-guarantee-policy-structure
- name: Hotel Search Hotel Product Guests Structure
  property_count: 2
  slug: hotel-search-hotel-product-guests-structure
- name: Hotel Search Hotel Product Hold Policy Structure
  property_count: 1
  slug: hotel-search-hotel-product-hold-policy-structure
- name: Hotel Search Hotel Product Hotel Price Structure
  property_count: 7
  slug: hotel-search-hotel-product-hotel-price-structure
- name: Hotel Search Hotel Product Payment Policy Structure
  property_count: 2
  slug: hotel-search-hotel-product-payment-policy-structure
- name: Hotel Search Hotel Product Policy Details Structure
  property_count: 7
  slug: hotel-search-hotel-product-policy-details-structure
- name: Hotel Search Hotel Product Price Variation Structure
  property_count: 7
  slug: hotel-search-hotel-product-price-variation-structure
- name: Hotel Search Hotel Product Price Variations Structure
  property_count: 2
  slug: hotel-search-hotel-product-price-variations-structure
- name: Hotel Search Hotel Product Rate Family Structure
  property_count: 2
  slug: hotel-search-hotel-product-rate-family-structure
- name: Hotel Search Hotel Product Room Details Structure
  property_count: 3
  slug: hotel-search-hotel-product-room-details-structure
- name: Hotel Search Hotel Structure
  property_count: 6
  slug: hotel-search-hotel-structure
- name: Hotel Search Markup Structure
  property_count: 1
  slug: hotel-search-markup-structure
- name: Hotel Search Method Structure
  property_count: 0
  slug: hotel-search-method-structure
- name: Hotel Search Multi Response Structure
  property_count: 1
  slug: hotel-search-multi-response-structure
- name: Hotel Search Payment Type Structure
  property_count: 0
  slug: hotel-search-payment-type-structure
- name: Hotel Search Price Structure
  property_count: 5
  slug: hotel-search-price-structure
- name: Hotel Search Pricing Response Structure
  property_count: 1
  slug: hotel-search-pricing-response-structure
- name: Hotel Search Qualified Free Text Structure
  property_count: 2
  slug: hotel-search-qualified-free-text-structure
- name: Hotel Search Tax Structure
  property_count: 8
  slug: hotel-search-tax-structure
- name: Hotel Search Type Structure
  property_count: 0
  slug: hotel-search-type-structure
- name: Location Score Category Rated Areas Structure
  property_count: 0
  slug: location-score-category-rated-areas-structure
- name: Location Score Meta Structure
  property_count: 2
  slug: location-score-meta-structure
- name: Location Score Response Error Structure
  property_count: 1
  slug: location-score-response-error-structure
- name: Location Score Response Location Score Structure
  property_count: 3
  slug: location-score-response-location-score-structure
- name: Location Score Warning Structure
  property_count: 4
  slug: location-score-warning-structure
- name: On Demand Flight Status Aircraft Equipment Structure
  property_count: 1
  slug: on-demand-flight-status-aircraft-equipment-structure
- name: On Demand Flight Status Arrival Structure
  property_count: 3
  slug: on-demand-flight-status-arrival-structure
- name: On Demand Flight Status Collection Meta Structure
  property_count: 2
  slug: on-demand-flight-status-collection-meta-structure
- name: On Demand Flight Status Dated Flight Structure
  property_count: 6
  slug: on-demand-flight-status-dated-flight-structure
- name: On Demand Flight Status Delay Structure
  property_count: 1
  slug: on-demand-flight-status-delay-structure
- name: On Demand Flight Status Departure Structure
  property_count: 3
  slug: on-demand-flight-status-departure-structure
- name: On Demand Flight Status Error 400 Structure
  property_count: 1
  slug: on-demand-flight-status-error-400-structure
- name: On Demand Flight Status Error 401 Structure
  property_count: 1
  slug: on-demand-flight-status-error-401-structure
- name: On Demand Flight Status Error 500 Structure
  property_count: 1
  slug: on-demand-flight-status-error-500-structure
- name: On Demand Flight Status Flight Designator Structure
  property_count: 3
  slug: on-demand-flight-status-flight-designator-structure
- name: On Demand Flight Status Flight Point Structure
  property_count: 3
  slug: on-demand-flight-status-flight-point-structure
- name: On Demand Flight Status Gate Structure
  property_count: 1
  slug: on-demand-flight-status-gate-structure
- name: On Demand Flight Status Issue Structure
  property_count: 5
  slug: on-demand-flight-status-issue-structure
- name: On Demand Flight Status Leg Structure
  property_count: 4
  slug: on-demand-flight-status-leg-structure
- name: On Demand Flight Status Partnership Structure
  property_count: 1
  slug: on-demand-flight-status-partnership-structure
- name: On Demand Flight Status Segment Structure
  property_count: 4
  slug: on-demand-flight-status-segment-structure
- name: On Demand Flight Status Terminal Structure
  property_count: 1
  slug: on-demand-flight-status-terminal-structure
- name: On Demand Flight Status Timing Structure
  property_count: 3
  slug: on-demand-flight-status-timing-structure
- name: Points Of Interest Collection Meta Structure
  property_count: 2
  slug: points-of-interest-collection-meta-structure
- name: Points Of Interest Error 400 Structure
  property_count: 1
  slug: points-of-interest-error-400-structure
- name: Points Of Interest Error 404 Structure
  property_count: 1
  slug: points-of-interest-error-404-structure
- name: Points Of Interest Error 500 Structure
  property_count: 1
  slug: points-of-interest-error-500-structure
- name: Points Of Interest Geo Code Structure
  property_count: 2
  slug: points-of-interest-geo-code-structure
- name: Points Of Interest Issue Structure
  property_count: 5
  slug: points-of-interest-issue-structure
- name: Points Of Interest Links Structure
  property_count: 2
  slug: points-of-interest-links-structure
- name: Points Of Interest Location Structure
  property_count: 9
  slug: points-of-interest-location-structure
- name: Safe Place Collection Meta Structure
  property_count: 2
  slug: safe-place-collection-meta-structure
- name: Safe Place Error 400 Structure
  property_count: 1
  slug: safe-place-error-400-structure
- name: Safe Place Error 404 Structure
  property_count: 1
  slug: safe-place-error-404-structure
- name: Safe Place Error 500 Structure
  property_count: 1
  slug: safe-place-error-500-structure
- name: Safe Place Geo Code Structure
  property_count: 2
  slug: safe-place-geo-code-structure
- name: Safe Place Issue Structure
  property_count: 5
  slug: safe-place-issue-structure
- name: Safe Place Links Structure
  property_count: 3
  slug: safe-place-links-structure
- name: Safe Place Location Structure
  property_count: 6
  slug: safe-place-location-structure
- name: Safe Place Safety Rated Location Structure
  property_count: 0
  slug: safe-place-safety-rated-location-structure
- name: Safe Place Safety Score Structure
  property_count: 7
  slug: safe-place-safety-score-structure
- name: Seatmap Display Additional Service Type Structure
  property_count: 0
  slug: seatmap-display-additional-service-type-structure
- name: Seatmap Display Address Structure
  property_count: 9
  slug: seatmap-display-address-structure
- name: Seatmap Display Aircraft Cabin Amenities Beverage Structure
  property_count: 0
  slug: seatmap-display-aircraft-cabin-amenities-beverage-structure
- name: Seatmap Display Aircraft Cabin Amenities Entertainment Structure
  property_count: 0
  slug: seatmap-display-aircraft-cabin-amenities-entertainment-structure
- name: Seatmap Display Aircraft Cabin Amenities Food Structure
  property_count: 0
  slug: seatmap-display-aircraft-cabin-amenities-food-structure
- name: Seatmap Display Aircraft Cabin Amenities Power Structure
  property_count: 0
  slug: seatmap-display-aircraft-cabin-amenities-power-structure
- name: Seatmap Display Aircraft Cabin Amenities Structure
  property_count: 6
  slug: seatmap-display-aircraft-cabin-amenities-structure
- name: Seatmap Display Aircraft Cabin Amenities Wifi Structure
  property_count: 0
  slug: seatmap-display-aircraft-cabin-amenities-wifi-structure
- name: Seatmap Display Aircraft Equipment Structure
  property_count: 1
  slug: seatmap-display-aircraft-equipment-structure
- name: Seatmap Display Amenity Media Structure
  property_count: 4
  slug: seatmap-display-amenity-media-structure
- name: Seatmap Display Amenity Seat Structure
  property_count: 5
  slug: seatmap-display-amenity-seat-structure
- name: Seatmap Display Amenity Structure
  property_count: 1
  slug: seatmap-display-amenity-structure
- name: Seatmap Display Available Seats Counter Structure
  property_count: 2
  slug: seatmap-display-available-seats-counter-structure
- name: Seatmap Display Baggage Allowance Structure
  property_count: 4
  slug: seatmap-display-baggage-allowance-structure
- name: Seatmap Display Base Name Structure
  property_count: 3
  slug: seatmap-display-base-name-structure
- name: Seatmap Display Co2 Emission Structure
  property_count: 3
  slug: seatmap-display-co2-emission-structure
- name: Seatmap Display Collection Meta Structure
  property_count: 2
  slug: seatmap-display-collection-meta-structure
- name: Seatmap Display Contact Dictionary Structure
  property_count: 3
  slug: seatmap-display-contact-dictionary-structure
- name: Seatmap Display Contact Purpose Structure
  property_count: 0
  slug: seatmap-display-contact-purpose-structure
- name: Seatmap Display Contact Structure
  property_count: 0
  slug: seatmap-display-contact-structure
- name: Seatmap Display Coordinates Structure
  property_count: 2
  slug: seatmap-display-coordinates-structure
- name: Seatmap Display Deck Configuration Structure
  property_count: 9
  slug: seatmap-display-deck-configuration-structure
- name: Seatmap Display Deck Structure
  property_count: 4
  slug: seatmap-display-deck-structure
- name: Seatmap Display Discount Structure
  property_count: 5
  slug: seatmap-display-discount-structure
- name: Seatmap Display Discount Traveler Type Structure
  property_count: 0
  slug: seatmap-display-discount-traveler-type-structure
- name: Seatmap Display Discount Type Structure
  property_count: 0
  slug: seatmap-display-discount-type-structure
- name: Seatmap Display Document Structure
  property_count: 7
  slug: seatmap-display-document-structure
- name: Seatmap Display Document Type Structure
  property_count: 0
  slug: seatmap-display-document-type-structure
- name: Seatmap Display Elementary Price Structure
  property_count: 2
  slug: seatmap-display-elementary-price-structure
- name: Seatmap Display Emergency Contact Structure
  property_count: 4
  slug: seatmap-display-emergency-contact-structure
- name: Seatmap Display Error 400 Structure
  property_count: 1
  slug: seatmap-display-error-400-structure
- name: Seatmap Display Error 404 Structure
  property_count: 1
  slug: seatmap-display-error-404-structure
- name: Seatmap Display Error 500 Structure
  property_count: 1
  slug: seatmap-display-error-500-structure
- name: Seatmap Display Extended Price Structure
  property_count: 0
  slug: seatmap-display-extended-price-structure
- name: Seatmap Display Facility Dictionary Structure
  property_count: 0
  slug: seatmap-display-facility-dictionary-structure
- name: Seatmap Display Facility Structure
  property_count: 5
  slug: seatmap-display-facility-structure
- name: Seatmap Display Fare Rules Structure
  property_count: 2
  slug: seatmap-display-fare-rules-structure
- name: Seatmap Display Fee Structure
  property_count: 2
  slug: seatmap-display-fee-structure
- name: Seatmap Display Fee Type Structure
  property_count: 0
  slug: seatmap-display-fee-type-structure
- name: Seatmap Display Flight End Point Structure
  property_count: 3
  slug: seatmap-display-flight-end-point-structure
- name: Seatmap Display Flight Offer Source Structure
  property_count: 0
  slug: seatmap-display-flight-offer-source-structure
- name: Seatmap Display Flight Offer Structure
  property_count: 16
  slug: seatmap-display-flight-offer-structure
- name: Seatmap Display Flight Segment Structure
  property_count: 8
  slug: seatmap-display-flight-segment-structure
- name: Seatmap Display Flight Stop Structure
  property_count: 5
  slug: seatmap-display-flight-stop-structure
- name: Seatmap Display Identity Document Structure
  property_count: 0
  slug: seatmap-display-identity-document-structure
- name: Seatmap Display Issue Structure
  property_count: 5
  slug: seatmap-display-issue-structure
- name: Seatmap Display Link Structure
  property_count: 3
  slug: seatmap-display-link-structure
- name: Seatmap Display Location Entry Structure
  property_count: 0
  slug: seatmap-display-location-entry-structure
- name: Seatmap Display Location Value Structure
  property_count: 2
  slug: seatmap-display-location-value-structure
- name: Seatmap Display Loyalty Program Structure
  property_count: 2
  slug: seatmap-display-loyalty-program-structure
- name: Seatmap Display Name Structure
  property_count: 0
  slug: seatmap-display-name-structure
- name: Seatmap Display Operating Flight Structure
  property_count: 3
  slug: seatmap-display-operating-flight-structure
- name: Seatmap Display Phone Device Type Structure
  property_count: 0
  slug: seatmap-display-phone-device-type-structure
- name: Seatmap Display Phone Structure
  property_count: 9
  slug: seatmap-display-phone-structure
- name: Seatmap Display Price Structure
  property_count: 5
  slug: seatmap-display-price-structure
- name: Seatmap Display Pricing Options Fare Type Structure
  property_count: 0
  slug: seatmap-display-pricing-options-fare-type-structure
- name: Seatmap Display Qualified Free Text Structure
  property_count: 2
  slug: seatmap-display-qualified-free-text-structure
- name: Seatmap Display Seat Characteristic Dictionary Structure
  property_count: 0
  slug: seatmap-display-seat-characteristic-dictionary-structure
- name: Seatmap Display Seat Map Structure
  property_count: 15
  slug: seatmap-display-seat-map-structure
- name: Seatmap Display Seat Structure
  property_count: 5
  slug: seatmap-display-seat-structure
- name: Seatmap Display Seatmap Traveler Pricing Structure
  property_count: 3
  slug: seatmap-display-seatmap-traveler-pricing-structure
- name: Seatmap Display Segment Structure
  property_count: 0
  slug: seatmap-display-segment-structure
- name: Seatmap Display Service Name Structure
  property_count: 0
  slug: seatmap-display-service-name-structure
- name: Seatmap Display Slice Dice Indicator Structure
  property_count: 0
  slug: seatmap-display-slice-dice-indicator-structure
- name: Seatmap Display Stakeholder Gender Structure
  property_count: 0
  slug: seatmap-display-stakeholder-gender-structure
- name: Seatmap Display Stakeholder Structure
  property_count: 5
  slug: seatmap-display-stakeholder-structure
- name: Seatmap Display Tax Structure
  property_count: 2
  slug: seatmap-display-tax-structure
- name: Seatmap Display Term And Condition Structure
  property_count: 5
  slug: seatmap-display-term-and-condition-structure
- name: Seatmap Display Travel Class Structure
  property_count: 0
  slug: seatmap-display-travel-class-structure
- name: Seatmap Display Traveler Pricing Fare Option Structure
  property_count: 0
  slug: seatmap-display-traveler-pricing-fare-option-structure
- name: Seatmap Display Traveler Structure
  property_count: 0
  slug: seatmap-display-traveler-structure
- name: Seatmap Display Traveler Type Structure
  property_count: 0
  slug: seatmap-display-traveler-type-structure
- name: Tours And Activities Activity Structure
  property_count: 12
  slug: tours-and-activities-activity-structure
- name: Tours And Activities Collection Meta Structure
  property_count: 2
  slug: tours-and-activities-collection-meta-structure
- name: Tours And Activities Elementary Price Structure
  property_count: 2
  slug: tours-and-activities-elementary-price-structure
- name: Tours And Activities Error 400 Structure
  property_count: 1
  slug: tours-and-activities-error-400-structure
- name: Tours And Activities Error 404 Structure
  property_count: 1
  slug: tours-and-activities-error-404-structure
- name: Tours And Activities Error 500 Structure
  property_count: 1
  slug: tours-and-activities-error-500-structure
- name: Tours And Activities Geo Code Structure
  property_count: 2
  slug: tours-and-activities-geo-code-structure
- name: Tours And Activities Issue Structure
  property_count: 5
  slug: tours-and-activities-issue-structure
- name: Tours And Activities Link Structure
  property_count: 2
  slug: tours-and-activities-link-structure
- name: Transfer Book Address Common Structure
  property_count: 5
  slug: transfer-book-address-common-structure
- name: Transfer Book Address Structure
  property_count: 7
  slug: transfer-book-address-structure
- name: Transfer Book Agency Structure
  property_count: 1
  slug: transfer-book-agency-structure
- name: Transfer Book Baggage Structure
  property_count: 2
  slug: transfer-book-baggage-structure
- name: Transfer Book Cancellation Rule Structure
  property_count: 7
  slug: transfer-book-cancellation-rule-structure
- name: Transfer Book Contact Structure
  property_count: 2
  slug: transfer-book-contact-structure
- name: Transfer Book Contact With Address Structure
  property_count: 0
  slug: transfer-book-contact-with-address-structure
- name: Transfer Book Corporation Structure
  property_count: 2
  slug: transfer-book-corporation-structure
- name: Transfer Book Credit Card Structure
  property_count: 5
  slug: transfer-book-credit-card-structure
- name: Transfer Book Discount Code Structure
  property_count: 2
  slug: transfer-book-discount-code-structure
- name: Transfer Book Distance Structure
  property_count: 2
  slug: transfer-book-distance-structure
- name: Transfer Book Equipment Structure
  property_count: 8
  slug: transfer-book-equipment-structure
- name: Transfer Book Error 400 Structure
  property_count: 1
  slug: transfer-book-error-400-structure
- name: Transfer Book Error 401 Structure
  property_count: 1
  slug: transfer-book-error-401-structure
- name: Transfer Book Error 500 Structure
  property_count: 1
  slug: transfer-book-error-500-structure
- name: Transfer Book Extra Service Structure
  property_count: 10
  slug: transfer-book-extra-service-structure
- name: Transfer Book Fee Structure
  property_count: 0
  slug: transfer-book-fee-structure
- name: Transfer Book Issue Structure
  property_count: 5
  slug: transfer-book-issue-structure
- name: Transfer Book Location Structure
  property_count: 6
  slug: transfer-book-location-structure
- name: Transfer Book Loyalty Number Structure
  property_count: 2
  slug: transfer-book-loyalty-number-structure
- name: Transfer Book Name Structure
  property_count: 4
  slug: transfer-book-name-structure
- name: Transfer Book Partner Info Structure
  property_count: 1
  slug: transfer-book-partner-info-structure
- name: Transfer Book Passenger Characteristics Structure
  property_count: 2
  slug: transfer-book-passenger-characteristics-structure
- name: Transfer Book Passenger Structure
  property_count: 0
  slug: transfer-book-passenger-structure
- name: Transfer Book Payment Structure
  property_count: 4
  slug: transfer-book-payment-structure
- name: Transfer Book Points And Cash Structure
  property_count: 1
  slug: transfer-book-points-and-cash-structure
- name: Transfer Book Quotation Structure
  property_count: 0
  slug: transfer-book-quotation-structure
- name: Transfer Book Seat Structure
  property_count: 3
  slug: transfer-book-seat-structure
- name: Transfer Book Service Provider Structure
  property_count: 8
  slug: transfer-book-service-provider-structure
- name: Transfer Book Stop Over Structure
  property_count: 3
  slug: transfer-book-stop-over-structure
- name: Transfer Book Tax Structure
  property_count: 0
  slug: transfer-book-tax-structure
- name: Transfer Book Transfer Order Structure
  property_count: 6
  slug: transfer-book-transfer-order-structure
- name: Transfer Book Transfer Reservation Structure
  property_count: 0
  slug: transfer-book-transfer-reservation-structure
- name: Transfer Book Transfer Structure
  property_count: 17
  slug: transfer-book-transfer-structure
- name: Transfer Book Transportation Type Structure
  property_count: 0
  slug: transfer-book-transportation-type-structure
- name: Transfer Book Travel Segment Location Structure
  property_count: 3
  slug: transfer-book-travel-segment-location-structure
- name: Transfer Book Travel Segment Structure
  property_count: 4
  slug: transfer-book-travel-segment-structure
- name: Transfer Book Vehicle Structure
  property_count: 6
  slug: transfer-book-vehicle-structure
- name: Transfer Management Error 400 Structure
  property_count: 1
  slug: transfer-management-error-400-structure
- name: Transfer Management Error 401 Structure
  property_count: 1
  slug: transfer-management-error-401-structure
- name: Transfer Management Error 404 Structure
  property_count: 1
  slug: transfer-management-error-404-structure
- name: Transfer Management Error 500 Structure
  property_count: 1
  slug: transfer-management-error-500-structure
- name: Transfer Management Issue Structure
  property_count: 5
  slug: transfer-management-issue-structure
- name: Transfer Management Transfer Cancellation Structure
  property_count: 2
  slug: transfer-management-transfer-cancellation-structure
- name: Transfer Search Address Common Structure
  property_count: 5
  slug: transfer-search-address-common-structure
- name: Transfer Search Address Structure
  property_count: 7
  slug: transfer-search-address-structure
- name: Transfer Search Baggage Structure
  property_count: 2
  slug: transfer-search-baggage-structure
- name: Transfer Search Cancellation Rule Structure
  property_count: 7
  slug: transfer-search-cancellation-rule-structure
- name: Transfer Search Contact Structure
  property_count: 2
  slug: transfer-search-contact-structure
- name: Transfer Search Contact With Address Structure
  property_count: 0
  slug: transfer-search-contact-with-address-structure
- name: Transfer Search Discount Code Structure
  property_count: 2
  slug: transfer-search-discount-code-structure
- name: Transfer Search Distance Structure
  property_count: 2
  slug: transfer-search-distance-structure
- name: Transfer Search Equipment Structure
  property_count: 8
  slug: transfer-search-equipment-structure
- name: Transfer Search Error 400 Structure
  property_count: 1
  slug: transfer-search-error-400-structure
- name: Transfer Search Error 401 Structure
  property_count: 1
  slug: transfer-search-error-401-structure
- name: Transfer Search Error 500 Structure
  property_count: 1
  slug: transfer-search-error-500-structure
- name: Transfer Search Extra Service Structure
  property_count: 10
  slug: transfer-search-extra-service-structure
- name: Transfer Search Fee Structure
  property_count: 0
  slug: transfer-search-fee-structure
- name: Transfer Search Issue Structure
  property_count: 5
  slug: transfer-search-issue-structure
- name: Transfer Search Location Structure
  property_count: 6
  slug: transfer-search-location-structure
- name: Transfer Search Partner Info Structure
  property_count: 1
  slug: transfer-search-partner-info-structure
- name: Transfer Search Passenger Characteristics Structure
  property_count: 2
  slug: transfer-search-passenger-characteristics-structure
- name: Transfer Search Points And Cash Structure
  property_count: 1
  slug: transfer-search-points-and-cash-structure
- name: Transfer Search Quotation Structure
  property_count: 0
  slug: transfer-search-quotation-structure
- name: Transfer Search Seat Structure
  property_count: 3
  slug: transfer-search-seat-structure
- name: Transfer Search Service Provider Structure
  property_count: 8
  slug: transfer-search-service-provider-structure
- name: Transfer Search Stop Over Request Structure
  property_count: 12
  slug: transfer-search-stop-over-request-structure
- name: Transfer Search Stop Over Structure
  property_count: 3
  slug: transfer-search-stop-over-structure
- name: Transfer Search Tax Structure
  property_count: 0
  slug: transfer-search-tax-structure
- name: Transfer Search Transfer Offer Post Structure
  property_count: 0
  slug: transfer-search-transfer-offer-post-structure
- name: Transfer Search Transfer Offer Structure
  property_count: 0
  slug: transfer-search-transfer-offer-structure
- name: Transfer Search Transportation Type Structure
  property_count: 0
  slug: transfer-search-transportation-type-structure
- name: Transfer Search Travel Segment Location Structure
  property_count: 3
  slug: transfer-search-travel-segment-location-structure
- name: Transfer Search Travel Segment Structure
  property_count: 4
  slug: transfer-search-travel-segment-structure
- name: Transfer Search Vehicle Structure
  property_count: 6
  slug: transfer-search-vehicle-structure
- name: Travel Recommendations Meta Structure
  property_count: 2
  slug: travel-recommendations-meta-structure
- name: Travel Recommendations Recommended Location Structure
  property_count: 0
  slug: travel-recommendations-recommended-location-structure
- name: Travel Recommendations Response Error Structure
  property_count: 1
  slug: travel-recommendations-response-error-structure
- name: Travel Recommendations Response Recommended Location Structure
  property_count: 3
  slug: travel-recommendations-response-recommended-location-structure
- name: Travel Recommendations Warning Structure
  property_count: 4
  slug: travel-recommendations-warning-structure
- name: Trip Purpose Prediction Defaults Structure
  property_count: 1
  slug: trip-purpose-prediction-defaults-structure
- name: Trip Purpose Prediction Error 400 Structure
  property_count: 1
  slug: trip-purpose-prediction-error-400-structure
- name: Trip Purpose Prediction Error 500 Structure
  property_count: 1
  slug: trip-purpose-prediction-error-500-structure
- name: Trip Purpose Prediction Issue Structure
  property_count: 5
  slug: trip-purpose-prediction-issue-structure
- name: Trip Purpose Prediction Links Structure
  property_count: 3
  slug: trip-purpose-prediction-links-structure
- name: Trip Purpose Prediction Meta Structure
  property_count: 2
  slug: trip-purpose-prediction-meta-structure
- name: Trip Purpose Prediction Prediction Result Type Structure
  property_count: 0
  slug: trip-purpose-prediction-prediction-result-type-structure
- name: Trip Purpose Prediction Prediction Structure
  property_count: 2
  slug: trip-purpose-prediction-prediction-structure
- name: Trip Purpose Prediction Purpose Prediction Structure
  property_count: 5
  slug: trip-purpose-prediction-purpose-prediction-structure
jsonld:
- class_count: 57
  name: Amadeus Context
  property_count: 21
  slug: amadeus-context
- class_count: 13
  name: Amadeus Hotel Content Context
  property_count: 37
  slug: amadeus-hotel-content-context
- class_count: 4
  name: Amadeus Hotel List Context
  property_count: 12
  slug: amadeus-hotel-list-context
layout: provider
modified: '2026-05-30'
name: Amadeus
nav: Providers
network: true
overview: 'Amadeus publishes 40 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Airlines API, Airport Ontime Prediction API, Availibility API, and 25 more. Tagged areas include Travel, Travel Technology, Reservations, Flights, and Hotels.


  The Amadeus catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 2 Spectral governance rulesets.


  Amadeus'' developer surface includes authentication, signup flow, developer console, pricing, documentation, getting-started guide, engineering blog, and 78 more developer resources.'
plans:
- name: Amadeus Plans Pricing
  plan_count: 0
  slug: amadeus-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Amadeus Rate Limits
  slug: amadeus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amadeus — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amadeus-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Amadeus API Rules
  rule_count: 32
  severity_counts:
    error: 6
    hint: 0
    info: 12
    warn: 14
  slug: amadeus-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 15.1
      score: 22.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.98
  coverage:
    artifact_dirs: 42
    catalog_earned: 68.4
    catalog_earned_first_party: 0.0
    catalog_gap: 46.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 63.3
    developer_ergonomics: 45.9
    discoverability: 89.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 7.1
      derived: 2
      marker_coverage: 60.7
      total: 28
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amadeus/amadeus-2026-06-20T171604.png
security:
- kind: authentication
  name: Amadeus Authentication
  slug: amadeus-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Amadeus Domain Security
  slug: amadeus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amadeus Vulnerability Disclosure
  slug: amadeus-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: amadeus-book-flight-order
  slug: amadeus-book-flight-order
  url: https://artifacts.apis.io/amadeus/skills/amadeus-book-flight-order.md
- name: amadeus-display-seatmaps
  slug: amadeus-display-seatmaps
  url: https://artifacts.apis.io/amadeus/skills/amadeus-display-seatmaps.md
- name: amadeus-oauth2-token-info
  slug: amadeus-oauth2-token-info
  url: https://artifacts.apis.io/amadeus/skills/amadeus-oauth2-token-info.md
- name: amadeus-shopping-flight-offer-flow
  slug: amadeus-shopping-flight-offer-flow
  url: https://artifacts.apis.io/amadeus/skills/amadeus-shopping-flight-offer-flow.md
slug: amadeus
solutions:
- description: 'Self-service catalog of 40+ REST APIs with free Test environment and pay-as-you-go Production environment. NOTE: scheduled for decommissioning 17 July 2026.'
  name: Amadeus for Developers Self-Service
- description: Enterprise developer portal and SLA-backed access to the full Amadeus distribution, ticketing, and operations APIs, including NDC content and Margins/Discounts not available in Self-Service.
  name: Amadeus Enterprise
- description: The underlying global distribution and travel technology platform powering airlines, hotels, ground transport, and travel agencies worldwide.
  name: Amadeus Travel Platform
tags:
- Travel
- Travel Technology
- Reservations
- Flights
- Hotels
- Airlines
- Hospitality
- Tours and Activities
- Cars and Transfers
- Destination Content
- Itinerary Management
- Trip Planning
- Artificial Intelligence
- Market Insights
use_cases:
- description: Build a full flight + hotel + activities OTA using Flight Offers Search, Hotel Search, Tours and Activities, Transfer Search, and the corresponding booking APIs.
  name: Online Travel Agency (OTA)
- description: Combine Flight Offers Search, Trip Purpose Prediction, and Hotel Search to deliver policy-aware corporate booking flows.
  name: Corporate Travel Tool
- description: Use Flight Inspiration Search, Flight Cheapest Date Search, Travel Recommendations, and Location Score to inspire destination choices.
  name: Travel Inspiration App
- description: Use On-Demand Flight Status, Airport On-Time Performance, and Flight Delay Prediction to build proactive disruption-aware traveler experiences.
  name: Flight Tracking and Status Apps
- description: Combine Hotel Search, Hotel Ratings, and Points of Interest to merchandise hotels with location context and review sentiment.
  name: Hotel Marketing and Merchandising
- description: Use Tours and Activities, Points of Interest, Safe Place, and Location Score to power destination marketing organization (DMO) experiences.
  name: Destination Marketing
- description: Use the Market Insights APIs (Most Booked, Most Traveled, Busiest Period) for demand and trend dashboards.
  name: Travel Analytics and BI
- description: Use Transfer Search, Transfer Book, and Transfer Management to add airport-to-hotel ground transport to an itinerary.
  name: Ground Transportation Booking
- description: Use the free Test environment, official SDKs, and amadeus4dev sample apps to ship a travel MVP in days.
  name: Hackathon and MVP Travel Apps
- description: Wrap Self-Service APIs in MCP servers (community implementations exist) to give LLM agents flight, hotel, and activity search and booking capabilities.
  name: AI Travel Agents
website: https://amadeus.com
---
