---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: openephemeris-com Agentic Access
  operation_count: 142
  slug: openephemeris-com-agentic-access
  summary_line: 142 operations · 49 acting
api_count: 1
apis:
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Map the cosmos to the earth. Astrocartography (ACG), cyclocartography (CCG), and Local Space endpoints. Returns GeoJSON feature collections—perfect for drawing maps in your app. **10 units per request
  name: openephemeris-com ACG API
  phrasing_intents:
  - id: aspects_acg_aspects_post
    intent: Calculate Astrocartography aspect lines
    question: How do I draw the aspect lines for a birth chart on a world map?
  - id: ccg_acg_ccg_post
    intent: Compute cyclocartography transit snapshots
    question: Can I see where a planet transits over a city over a time window?
  - id: acg_ccg_parans_post
    intent: Compute transit parans at a single epoch
    question: What transit parans are exact today for a given birth chart?
  - id: crossings_acg_crossings_post
    intent: Find where ACG lines cross
    question: Where do two astrocartography lines cross on the globe?
  - id: datasets_acg_datasets_get
    intent: List ACG datasets
    question: Which celestial body catalogs and aspect angles does Astrocartography support?
  - id: declination_lines_acg_declination_lines_post
    intent: Map declination parallel bands
    question: How do I map the latitude bands where two planets share or oppose declination?
  - id: HermeticLines_acg_hermetic_lines_post
    intent: Draw Hermetic lot lines
    question: How do I draw the Hermetic lot lines for a birth chart?
  - id: hits_acg_hits_post
    intent: Find ACG lines near a location
    question: Which astrocartography lines are closest to a given city?
  phrasing_ops: 14
  slug: openephemeris-com-acg-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Work with the earth's rhythms. Biodynamic planting profiles and multi-day agricultural calendars. **1 unit per request.**
  name: openephemeris-com Agricultural API
  phrasing_intents:
  - id: get_agro_calendar_endpoint_ephemeris_agro_calendar_get
    intent: Get a biodynamic monthly calendar
    question: What moon signs and aspects are favorable for planting each day this month?
  - id: get_agro_daily_endpoint_ephemeris_agro_daily_get
    intent: Get a biodynamic day profile
    question: What is the best day for transplanting in my garden this month?
  - id: get_void_of_course_endpoint_ephemeris_agro_void_of_course_get
    intent: Find the Void of Course Moon window
    question: When does the Void of Course Moon begin for a given Julian Day?
  phrasing_ops: 3
  slug: openephemeris-com-agricultural-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  conformant_ops: 0
  description: Discover the API schema and current contract hash. **Free — not metered.**
  name: openephemeris-com API Metadata API
  phrasing_intents:
  - id: root__get
    intent: Get API root and documentation links
    question: Where is the Open Ephemeris API documentation?
  - id: get_supported_house_systems_ephemeris_house_systems_get
    intent: List supported house systems
    question: Which house systems can I use for a natal chart?
  - id: get_natal_request_schema_ephemeris_schemas_natal_request_get
    intent: Get the natal chart request format
    question: What fields does a natal chart request need?
  - id: get_natal_response_schema_ephemeris_schemas_natal_response_get
    intent: Get the natal chart response format
    question: What does a natal chart response contain?
  - id: get_supported_metadata_ephemeris_supported_metadata_get
    intent: List supported metadata enums
    question: Which sign elements and modalities does the API support?
  - id: get_supported_objects_ephemeris_supported_objects_get
    intent: List supported celestial objects
    question: Which planets and points can I include in a chart?
  - id: get_openapi_schema_meta_openapi_json_get
    intent: Get the OpenAPI schema
    question: Can I generate a type-safe client from the OpenAPI schema?
  - id: get_api_version_meta_version_get
    intent: Get the API version and contract hash
    question: Which API version am I on, and what is its contract hash?
  phrasing_ops: 8
  slug: openephemeris-com-api-metadata-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Mark the turning of the wheel. Cross-quarter days, exact moon phases, and lunar standstills. **10 units per request.**
  name: openephemeris-com Calendar API
  phrasing_intents:
  - id: cross_quarter_calendar_astrology_cross_quarter_get
    intent: Get the true astronomical Wheel of the Year
    question: When are the true cross-quarter days between solstices and equinoxes?
  - id: lunar_standstill_calendar_astrology_lunar_standstill_get
    intent: Check the lunar nodal cycle status
    question: Is the Moon currently in a Major or Minor Standstill?
  - id: moon_phases_calendar_astrology_moon_phases_get
    intent: Get the 8-phase lunar cycle and next phases
    question: What is the Moon's current phase and illumination?
  phrasing_ops: 3
  slug: openephemeris-com-calendar-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Explore our extensive reference catalogs. See all supported planets, asteroids, fixed stars, and star groups available for calculation. **Free — not metered.**
  name: openephemeris-com Catalogs API
  phrasing_intents:
  - id: get_bodies_catalog_catalogs_bodies_get
    intent: List natal bodies for a chart
    question: Which planets and asteroids can I pick for a natal chart?
  - id: get_fixed_stars_catalogs_fixed_stars_get
    intent: List fixed stars
    question: Which fixed stars are in the built-in star catalog?
  - id: get_fixed_star_groups_catalogs_fixed_stars_groups_get
    intent: List fixed star group identifiers
    question: What named groups of fixed stars exist?
  phrasing_ops: 3
  slug: openephemeris-com-catalogs-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Eastern insights. BaZi (Four Pillars) charts, element balance, luck pillars, ten gods analysis, compatibility, solar terms, and the Chinese zodiac. **1 unit per request** (element-balance, luck-pillar
  name: openephemeris-com Chinese API
  phrasing_intents:
  - id: bazi_chart_chinese_bazi_post
    intent: Calculate a Four Pillars (BaZi) chart
    question: How do I get the Heavenly Stems and Earthly Branches for a birth date?
  - id: bazi_annual_pillar_chinese_bazi_annual_pillar_post
    intent: Get the annual pillar for a year
    question: What is the Liu Nian (annual pillar) for a given Gregorian year?
  - id: bazi_chart_render_chinese_bazi_chart_post
    intent: Render a BaZi chart as an image
    question: Can I get a finished BaZi chart as an SVG or PNG?
  - id: bazi_compatibility_chinese_bazi_compatibility_post
    intent: Assess compatibility of two BaZi charts
    question: How compatible are two people's BaZi charts?
  - id: bazi_element_balance_chinese_bazi_element_balance_post
    intent: Balance the Five Elements in a BaZi chart
    question: Which Five Elements are strong or weak in a BaZi chart?
  - id: bazi_luck_pillars_chinese_bazi_luck_pillars_post
    intent: Calculate Da Yun luck pillars
    question: What are the eight 10-year Da Yun luck pillars for a chart?
  - id: bazi_solar_terms_chinese_bazi_solar_terms_post
    intent: List the 24 solar terms for a year
    question: When are the 24 solar terms in a Gregorian year?
  - id: bazi_ten_gods_chinese_bazi_ten_gods_post
    intent: Analyze the Ten Gods in a BaZi chart
    question: Which Ten Gods (Shí Shén) does a chart have relative to the Day Master?
  phrasing_ops: 12
  slug: openephemeris-com-chinese-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Explore relationships and overlays. Cast synastry, composite, and transit-to-natal charts effortlessly. **3 units per request** (flat rate; does not scale by subject count).
  name: openephemeris-com Comparative API
  phrasing_intents:
  - id: calculate_composite_comparative_composite_post
    intent: Calculate a Davison composite chart
    question: How do I get a true relationship chart from two people's birth data?
  - id: calculate_composite_midpoint_comparative_composite_midpoint_post
    intent: Calculate a 2-person Sun midpoint
    question: Can I get just the Sun's midpoint longitude for a couple?
  - id: calculate_natal_transits_comparative_natal_transits_post
    intent: Compare a natal chart to transits
    question: How do I see a person's natal chart overlaid with current transits?
  - id: calculate_overlay_comparative_overlay_post
    intent: Create a lightweight chart overlay
    question: Can I overlay several charts without aspects?
  - id: calculate_synastry_comparative_synastry_post
    intent: Calculate a synastry chart
    question: How do I compare two people's charts synastry-style?
  phrasing_ops: 5
  slug: openephemeris-com-comparative-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Find the shadows. Calculate solar and lunar eclipses, global circumstances, next-visible searches, and Saros series data (solar eclipses only — lunar eclipse responses do not populate Saros fields). *
  name: openephemeris-com Eclipse API
  phrasing_intents:
  - id: get_besselian_elements_eclipse_besselian_elements_get
    intent: Get raw Besselian elements for an eclipse
    question: What are the Besselian elements X, Y, d, μ, l1, l2, f1, f2 for an eclipse?
  - id: get_lunar_eclipse_global_eclipse_lunar_global_get
    intent: Get global circumstances of a lunar eclipse
    question: When does the next lunar eclipse happen and what are its contact times?
  - id: get_next_eclipse_eclipse_next_get
    intent: Find the next eclipse after a date
    question: What is the next solar or lunar eclipse after today?
  - id: get_next_visible_eclipse_eclipse_next_visible_get
    intent: Find the next eclipse visible from a location
    question: When is the next solar eclipse visible from my coordinates?
  - id: get_solar_eclipse_global_eclipse_solar_global_get
    intent: Get global solar eclipse circumstances
    question: Where is the path of totality for an upcoming solar eclipse?
  - id: get_solar_eclipse_local_eclipse_solar_local_get
    intent: Get local solar eclipse circumstances
    question: What time will the next solar eclipse start and end at my location?
  phrasing_ops: 6
  slug: openephemeris-com-eclipse-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Find the best moment for a specific activity. Score a moment's viability, search a date range for top-ranked windows, track planetary stations, and search active aspects. **5 units per request.**
  name: openephemeris-com Electional API
  phrasing_intents:
  - id: ElectionalAngleCrossingsElectionalAngleCrossingsGet
    intent: Find when planets cross the angles at a place
    question: When does a planet rise or set at a given latitude and longitude?
  - id: ElectionalAspectSearchElectionalAspectSearchGet
    intent: Score aspects active at a time
    question: What aspects are applying at a specific date?
  - id: ElectionalFindWindowElectionalFindWindowGet
    intent: Find the best electional windows in a range
    question: What are the best astrological windows in a date range?
  - id: ElectionalMomentAnalysisElectionalMomentAnalysisGet
    intent: Score an electional moment
    question: How viable is a specific moment for an election?
  - id: ElectionalNatalAngleCrossingsElectionalNatalAngleCrossingsPost
    intent: Find when transits hit a relocated natal angle
    question: When does a transiting planet hit my relocated Ascendant at a place?
  - id: ElectionalStationTrackerElectionalStationTrackerGet
    intent: Track retrograde and direct stations
    question: When does a planet go retrograde in a date range?
  phrasing_ops: 6
  slug: openephemeris-com-electional-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Discover the foundation of any chart. Get natal positions, houses, lots, core aspects, and fixed stars. Calculated with NASA-grade precision (JPL DE440, 1550–2650 CE). **1 unit per request** (the pren
  name: openephemeris-com Ephemeris API
  phrasing_intents:
  - id: angles_points_ephemeris_angles_points_post
    intent: Get ascendant, midheaven and vertex for a time and place
    question: What is the ascendant and midheaven for a birth time and place?
  - id: calculate_antiscia_ephemeris_antiscia_post
    intent: Calculate antiscia and contra-antiscia for planets
    question: Where are the antiscia of my planets?
  - id: aspect_check_ephemeris_aspect_check_post
    intent: Check aspects between two longitudes
    question: Are two planets in aspect at a given orb?
  - id: analyze_declinations_ephemeris_declinations_post
    intent: Find out-of-bounds planets and declination aspects
    question: Which planets are out of bounds by declination?
  - id: dignities_ephemeris_dignities_post
    intent: Calculate essential dignity scores
    question: How strong is each planet's essential dignity?
  - id: calculate_dispositor_tree_ephemeris_dispositor_tree_post
    intent: Build a dispositor tree from sign placements
    question: Who rules each planet's sign in my chart?
  - id: CalculateDraconicChart
    intent: Calculate a draconic chart
    question: What does my draconic chart look like?
  - id: calculate_fixed_stars_ephemeris_fixed_stars_post
    intent: Calculate fixed star positions
    question: Where are the fixed stars at a given time?
  phrasing_ops: 23
  slug: openephemeris-com-ephemeris-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  conformant_ops: 0
  description: System health and readiness checks. **Free — not metered.**
  name: openephemeris-com Health API
  phrasing_intents:
  - id: global_health_check_health_get
    intent: Check the API service is up
    question: Is the Open Ephemeris API up and responding?
  - id: detailed_health_check_health_detailed_get
    intent: Run a full health check with self-tests
    question: Does the API pass its internal calculation self-tests?
  phrasing_ops: 2
  slug: openephemeris-com-health-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Map the energetic blueprint. Bodygraphs, composite charts, transit fields, and pentas. **2 units per request** (transit-chart and composite are 3).
  name: openephemeris-com Human Design API
  phrasing_intents:
  - id: create_human_design_chart_human_design_chart_post
    intent: Generate a full Human Design bodygraph
    question: How do I get a full Human Design bodygraph from my birth details?
  - id: human_design_composite_human_design_composite_post
    intent: Generate a Human Design relationship chart
    question: How do I compare two people's Human Design charts to see their electromagnetic connection?
  - id: human_design_connection_matrix_human_design_connection_matrix_post
    intent: Analyze Human Design connections for a group
    question: How do I see the electromagnetic connections between a group of people?
  - id: opposition_chart_human_design_cycles_opposition_post
    intent: Calculate a planetary opposition chart
    question: When will a planet oppose my natal position, like Uranus at age 42?
  - id: planetary_return_chart_human_design_cycles_return_post
    intent: Calculate a planetary return chart
    question: What does my natal chart look like when a planet returns to its natal longitude?
  - id: solar_return_chart_human_design_cycles_solar_return_post
    intent: Calculate a Solar Return chart
    question: When does the Sun return to my natal degree each year?
  - id: human_design_extended_human_design_extended_post
    intent: Get extended Human Design placements
    question: Where are asteroids, Chiron and Lilith in my Human Design chart?
  - id: human_design_penta_human_design_penta_post
    intent: Generate a Penta group dynamics analysis
    question: How do I analyze the trans-auric forms of a group of people?
  phrasing_ops: 11
  slug: openephemeris-com-human-design-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Geocoding and timezone resolution to help you locate your charts accurately. **1 unit per request.**
  name: openephemeris-com Location Timezone API
  phrasing_intents:
  - id: autocomplete_location_location_autocomplete_get
    intent: Search locations by name
    question: How do I get city suggestions as a user types a location name?
  - id: reverse_geocode_location_reverse_get
    intent: Convert coordinates to a location name
    question: How do I get the city and timezone for a latitude and longitude?
  - id: timezone_coverage_timezone_coverage_get
    intent: Report historical timezone coverage
    question: Which historical timezone corrections cover my region?
  - id: timezone_lookup_timezone_lookup_post
    intent: Resolve a timezone from coordinates
    question: What IANA timezone is a given latitude and longitude in?
  - id: timezone_offset_timezone_offset_post
    intent: Get the UTC offset at a datetime for coordinates
    question: What is the UTC offset for a location at a specific time?
  phrasing_ops: 5
  slug: openephemeris-com-location-timezone-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Track the Moon's journey. Phases, aspects, void-of-course windows, and exact lunar ingresses. **1 unit per request.**
  name: openephemeris-com Lunar API
  phrasing_intents:
  - id: get_moon_aspects_endpoint_ephemeris_moon_aspects_get
    intent: Get Moon's aspects to planets
    question: Which planets is the Moon applying to or separating from right now?
  - id: get_moon_ingresses_endpoint_ephemeris_moon_ingresses_get
    intent: List Moon sign changes in a date range
    question: When does the Moon enter each zodiac sign over the next month?
  - id: get_lunar_phase_endpoint_ephemeris_moon_phase_get
    intent: Get the Moon's phase and illumination
    question: What phase is the Moon in today and how much is it illuminated?
  - id: get_void_of_course_endpoint_ephemeris_moon_void_of_course_get
    intent: Check if the Moon is void of course
    question: Is the Moon void of course at a given time?
  phrasing_ops: 4
  slug: openephemeris-com-lunar-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Look ahead (or behind). Find exact times for transits, cast solar & lunar returns, calculate progressions, and run traditional time-lord techniques (primary directions, firdaria, annual profections, z
  name: openephemeris-com Predictive API
  phrasing_intents:
  - id: calculate_progressed_chart_ephemeris_progressed_post
    intent: Calculate a progressed chart
    question: How far ahead does a progressed chart go?
  - id: mundane_chart_mundane_chart_post
    intent: Cast a mundane chart for an ingress or lunation
    question: When is the next New Moon at a given location?
  - id: eclipse_natal_hits_predictive_eclipses_natal_hits_post
    intent: Find eclipses that hit a natal chart
    question: Which eclipses in a date range hit my natal planets?
  - id: CalculatePrimaryDirections
    intent: Calculate Placidus semi-arc primary directions
    question: Which planets will reach my Ascendant by primary direction?
  - id: calculate_planetary_return_predictive_returns_post
    intent: Calculate a planetary return near a date
    question: When does a planet return to its natal longitude near a given date?
  - id: calculate_lunar_return_predictive_returns_lunar_post
    intent: Calculate a lunar return near a date
    question: When does the Moon return to its natal longitude near a given date?
  - id: calculate_solar_return_predictive_returns_solar_post
    intent: Find when the Sun returns to its natal longitude
    question: When is my solar return, the moment the Sun returns to its birth position, nearest a given date?
  - id: calculate_sky_recurrence_predictive_sky_recurrence_post
    intent: Find when the slow planets return together
    question: When will Jupiter, Saturn, Uranus, Neptune and Pluto all return to their natal longitudes together?
  phrasing_ops: 16
  slug: openephemeris-com-predictive-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Calculate tidal forces and lunar coastal influences. **1 unit per request.**
  name: openephemeris-com Tidal API
  phrasing_intents:
  - id: get_tidal_forcing_endpoint_tidal_forcing_get
    intent: Calculate tidal forcing for a location
    question: How strong is the gravitational tide at a place right now?
  phrasing_ops: 1
  slug: openephemeris-com-tidal-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Convert between time formats. Julian Day numbers, sidereal time, sunrise/sunset. **1 unit per request.**
  name: openephemeris-com Time Conversion API
  phrasing_intents:
  - id: get_delta_t_time_delta_t_get
    intent: Get the TT-UT1 time difference
    question: How many seconds apart are Terrestrial Time and UT1 on a given date?
  - id: get_equation_of_time_time_equation_of_time_get
    intent: Compute the Equation of Time
    question: How many minutes does a sundial need to be corrected by on a given Julian Day?
  - id: calculate_julian_day_time_julian_day_post
    intent: Convert a calendar date to Julian Day
    question: What Julian Day number corresponds to a given calendar date?
  - id: post_time_scales_time_scales_post
    intent: Convert between time scales
    question: How do I convert a Julian Day from UTC to Terrestrial Time?
  - id: get_sidereal_time_time_sidereal_get
    intent: Get sidereal time for a date
    question: What is the Greenwich Mean Sidereal Time on a given date?
  - id: get_solar_events_time_solar_event_get
    intent: Compute sunrise, sunset and solar transit
    question: When does the Sun rise and set at a given latitude and longitude?
  phrasing_ops: 6
  slug: openephemeris-com-time-conversion-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Vedic (Jyotish) calculations including Ayanamsha and the Navamsa (D-9) divisional chart. **1 unit per request.**
  name: openephemeris-com Vedic API
  phrasing_intents:
  - id: vedic_chart_vedic_chart_post
    intent: Generate a Vedic sidereal natal chart
    question: How do I get the sidereal positions of planets with nakshatras and divisional charts for a birth time?
  - id: vedic_kp_vedic_kp_post
    intent: Generate a Krishnamurti Paddhati (KP) chart
    question: How do I get a KP chart with each graha's sub and sub-sub lords?
  - id: vedic_matching_vedic_matching_post
    intent: Match two Vedic charts with Ashtakoota
    question: How do I calculate the Ashtakoota match between a boy and a girl?
  - id: vedic_panchang_vedic_panchang_post
    intent: Get the Vedic Panchang for a day
    question: What tithi, karana and yoga are in force on a given day at a place?
  - id: vedic_varshaphal_vedic_varshaphal_post
    intent: Cast a Tajika annual chart for a year of life
    question: How do I cast the Tajika annual chart for a person's next birthday?
  phrasing_ops: 5
  slug: openephemeris-com-vedic-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Explore the elegant dance of Venus. Synodic cycle analysis and Star Points. **1 unit per request.**
  name: openephemeris-com Venus Cycles API
  phrasing_intents:
  - id: get_venus_star_points_ephemeris_venus_star_points_post
    intent: Compute Venus star points for a birth
    question: What were the five Venus star points nearest my birth?
  - id: get_venus_conjunctions_ephemeris_venus_star_points_conjunctions_post
    intent: Find Sun-Venus conjunctions in a date range
    question: When did Venus have an inferior or superior conjunction in a given year?
  - id: get_eight_year_star_ephemeris_venus_star_points_eight_year_star_post
    intent: Compute Venus's 8-year star pattern
    question: What are the five Venus conjunctions spaced about 584 days apart?
  - id: get_venus_elongations_ephemeris_venus_star_points_elongations_post
    intent: Find Venus greatest elongations in a date range
    question: When did Venus reach its greatest elongation in a given period?
  - id: get_venus_phase_ephemeris_venus_star_points_phase_post
    intent: Check Venus's current visibility and phase
    question: Is Venus currently visible as a Morning or Evening Star?
  - id: get_venus_stations_ephemeris_venus_star_points_stations_post
    intent: Find Venus stationary points in a date range
    question: When did Venus go retrograde or direct in a given period?
  phrasing_ops: 6
  slug: openephemeris-com-venus-cycles-api
- baseURL: https://api.openephemeris.com
  baseurl_source: declared
  description: Render chart imagery. Generate natal chart wheels, comparative bi-wheels, and Human Design bodygraphs as SVG or PNG. Free on every tier, including Explorer. **2 units per request.**
  name: openephemeris-com Visualization API
  phrasing_intents:
  - id: generate_bi_wheel_visualization_bi_wheel_post
    intent: Generate a bi-wheel chart
    question: How do I generate a bi-wheel chart with two subjects?
  - id: GenerateBodygraphVisualization_visualization_bodygraph_post
    intent: Generate a Human Design bodygraph
    question: How do I generate a Human Design bodygraph from a birth time?
  - id: generate_chart_wheel_visualization_chart_wheel_post
    intent: Generate a chart wheel
    question: How do I generate a chart wheel for one subject?
  phrasing_ops: 3
  slug: openephemeris-com-visualization-api
artifact_total: 91
common:
- group: other
  href: https://artifacts.apis.io/openephemeris-com/capabilities/openephemeris-com-capability-edges.yml
  title: openephemeris-com Business Capability Map
  type: CapabilityMap
  url: capabilities/openephemeris-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openephemeris-com/agentic-access/openephemeris-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openephemeris-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/openephemeris-com/plans/openephemeris-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openephemeris-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openephemeris-com/rules/openephemeris-com-rules.yml
  title: ''
  type: Spectral
  url: rules/openephemeris-com-rules.yml
- group: design
  href: https://artifacts.apis.io/openephemeris-com/json-ld/openephemeris-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openephemeris-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/openephemeris-com/vocabulary/openephemeris-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openephemeris-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openephemeris-com/data-model/openephemeris-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openephemeris-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/openephemeris-com/security/openephemeris-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/openephemeris-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/openephemeris-com/errors/openephemeris-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openephemeris-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openephemeris-com/conformance/openephemeris-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openephemeris-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openephemeris-com/llms/openephemeris-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openephemeris-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/openephemeris-com/well-known/openephemeris-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openephemeris-com-security.txt
- group: agent
  href: https://artifacts.apis.io/openephemeris-com/well-known/openephemeris-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openephemeris-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/openephemeris-com/hosts/openephemeris-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openephemeris-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openephemeris-com/vendors/openephemeris-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openephemeris-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://openephemeris.com/support
- group: start
  title: ''
  type: Login
  url: https://openephemeris.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openephemeris
- group: operate
  title: ''
  type: ChangeLog
  url: https://openephemeris.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://openephemeris.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://openephemeris.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/openephemeris-com/authentication/openephemeris-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openephemeris-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openephemeris-com/security/openephemeris-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openephemeris-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openephemeris-com/security/openephemeris-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openephemeris-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openephemeris.com/
- group: docs
  title: ''
  type: Documentation
  url: https://openephemeris.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://openephemeris.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://openephemeris.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openephemeris.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openephemeris.com/privacy
- group: commercial
  href: https://artifacts.apis.io/openephemeris-com/terms/openephemeris-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openephemeris-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openephemeris-com/privacy/openephemeris-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openephemeris-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openephemeris-com/eligibility/openephemeris-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openephemeris-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/openephemeris-com/data-license/openephemeris-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openephemeris-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openephemeris/openephemeris-MCP
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openephemeris/openephemeris-sky-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openephemeris/openephemeris-claude-plugin
created: '2026-10-30'
description: Open Ephemeris provides a high‑precision ephemeris API for developers and AI agents, delivering sub‑arcsecond planetary positions, aspects, and full chart structures from NASA JPL DE440 data covering 1550‑2650 CE. The service powers astrology, human design, astro‑cartography, and compatibility engines with clean REST endpoints and MCP integration for ChatGPT and Claude, offering free trial credits and detailed documentation.
finops:
- has_sources: true
  method: derived
  name: openephemeris-com Finops
  primary_unit: ''
  service_category: ''
  slug: openephemeris-com-finops
  template: true
image: https://openephemeris.com/assets/brand/og-image.jpg
json_schemas:
- name: ACGCCGRequestPayload
  property_count: 17
  slug: openephemeris-com-acgccgrequest-payload
- name: ACGLocalSpaceRequestPayload
  property_count: 14
  slug: openephemeris-com-acglocal-space-request-payload
- name: ACGRequestPayload
  property_count: 13
  slug: openephemeris-com-acgrequest-payload
- name: AgroCalendarResponse
  property_count: 4
  slug: openephemeris-com-agro-calendar-response
- name: AgroDailyResponse
  property_count: 8
  slug: openephemeris-com-agro-daily-response
- name: OppositionRequest
  property_count: 14
  slug: openephemeris-com-app-api-routes-human-design-opposition-request
- name: PlanetaryReturnRequest
  property_count: 15
  slug: openephemeris-com-app-api-routes-human-design-planetary-return-request
- name: SolarReturnRequest
  property_count: 9
  slug: openephemeris-com-app-api-routes-human-design-solar-return-request
- name: BaZiAnnualPillarRequest
  property_count: 5
  slug: openephemeris-com-ba-zi-annual-pillar-request
- name: BaZiChartRenderRequest
  property_count: 14
  slug: openephemeris-com-ba-zi-chart-render-request
- name: BaZiLuckPillarsRequest
  property_count: 14
  slug: openephemeris-com-ba-zi-luck-pillars-request
- name: BaZiRequest
  property_count: 12
  slug: openephemeris-com-ba-zi-request
- name: BesselianElementsResponse
  property_count: 2
  slug: openephemeris-com-besselian-elements-response
- name: BiWheelRequest
  property_count: 3
  slug: openephemeris-com-bi-wheel-request
- name: CatalogBodiesResponse
  property_count: 8
  slug: openephemeris-com-catalog-bodies-response
- name: CatalogFixedStarGroupsResponse
  property_count: 5
  slug: openephemeris-com-catalog-fixed-star-groups-response
- name: CatalogFixedStarsResponse
  property_count: 7
  slug: openephemeris-com-catalog-fixed-stars-response
- name: ChartWheelRequest
  property_count: 2
  slug: openephemeris-com-chart-wheel-request
- name: ChineseCalendarConvertResponse
  property_count: 6
  slug: openephemeris-com-chinese-calendar-convert-response
- name: CrossQuarterResponse
  property_count: 3
  slug: openephemeris-com-cross-quarter-response
- name: DeltaTResponse
  property_count: 5
  slug: openephemeris-com-delta-tresponse
- name: ElectionalAngleCrossingsResponse
  property_count: 2
  slug: openephemeris-com-electional-angle-crossings-response
- name: ElectionalAspectSearchResponse
  property_count: 3
  slug: openephemeris-com-electional-aspect-search-response
- name: ElectionalMomentResponse
  property_count: 12
  slug: openephemeris-com-electional-moment-response
- name: ElectionalWindowResponse
  property_count: 2
  slug: openephemeris-com-electional-window-response
- name: HDTransitTimelineRequest
  property_count: 6
  slug: openephemeris-com-hdtransit-timeline-request
- name: HumanDesignChartRequest
  property_count: 11
  slug: openephemeris-com-human-design-chart-request
- name: HumanDesignExtendedRequest
  property_count: 10
  slug: openephemeris-com-human-design-extended-request
- name: JulianDayRequest
  property_count: 8
  slug: openephemeris-com-julian-day-request
- name: JulianDayResponse
  property_count: 5
  slug: openephemeris-com-julian-day-response
- name: LocationAutocompleteResponse
  property_count: 4
  slug: openephemeris-com-location-autocomplete-response
- name: LunarEclipseGlobalResponse
  property_count: 5
  slug: openephemeris-com-lunar-eclipse-global-response
- name: LunarPhaseResponse
  property_count: 18
  slug: openephemeris-com-lunar-phase-response
- name: LunarStandstillResponse
  property_count: 3
  slug: openephemeris-com-lunar-standstill-response
- name: MoonAspectsResponse
  property_count: 6
  slug: openephemeris-com-moon-aspects-response
- name: MoonIngressesResponse
  property_count: 4
  slug: openephemeris-com-moon-ingresses-response
- name: MoonPhasesResponse
  property_count: 3
  slug: openephemeris-com-moon-phases-response
- name: NatalAngleCrossingsRequest
  property_count: 10
  slug: openephemeris-com-natal-angle-crossings-request
- name: NatalAngleCrossingsResponse
  property_count: 2
  slug: openephemeris-com-natal-angle-crossings-response
- name: NatalChartEnhancedResponse
  property_count: 29
  slug: openephemeris-com-natal-chart-enhanced-response
- name: NextVisibleResponse
  property_count: 3
  slug: openephemeris-com-next-visible-response
- name: ReverseGeocodeResponse
  property_count: 8
  slug: openephemeris-com-reverse-geocode-response
- name: SiderealTimeResponse
  property_count: 5
  slug: openephemeris-com-sidereal-time-response
- name: SolarEclipseGlobalResponse
  property_count: 6
  slug: openephemeris-com-solar-eclipse-global-response
- name: SolarEclipseLocalResponse
  property_count: 6
  slug: openephemeris-com-solar-eclipse-local-response
- name: SolarEventResponse
  property_count: 5
  slug: openephemeris-com-solar-event-response
- name: TidalForcingResponse
  property_count: 9
  slug: openephemeris-com-tidal-forcing-response
- name: TimeScalesResponse
  property_count: 7
  slug: openephemeris-com-time-scales-response
- name: TimezoneLookupRequest
  property_count: 2
  slug: openephemeris-com-timezone-lookup-request
- name: TimezoneLookupResponse
  property_count: 7
  slug: openephemeris-com-timezone-lookup-response
- name: TimezoneOffsetRequest
  property_count: 8
  slug: openephemeris-com-timezone-offset-request
- name: TimezoneOffsetResponse
  property_count: 14
  slug: openephemeris-com-timezone-offset-response
- name: VedicChartRequest
  property_count: 15
  slug: openephemeris-com-vedic-chart-request
- name: VenusConjunctionsResponse
  property_count: 3
  slug: openephemeris-com-venus-conjunctions-response
- name: VenusEightYearStarResponse
  property_count: 3
  slug: openephemeris-com-venus-eight-year-star-response
- name: VenusElongationsResponse
  property_count: 3
  slug: openephemeris-com-venus-elongations-response
- name: VenusRangeRequest
  property_count: 4
  slug: openephemeris-com-venus-range-request
- name: VenusStarPointsRequest
  property_count: 4
  slug: openephemeris-com-venus-star-points-request
- name: VenusStarPointsResponse
  property_count: 4
  slug: openephemeris-com-venus-star-points-response
- name: VoCData
  property_count: 7
  slug: openephemeris-com-vo-cdata
- name: VoidOfCourseResponse
  property_count: 8
  slug: openephemeris-com-void-of-course-response
- name: ZiWeiRequest
  property_count: 11
  slug: openephemeris-com-zi-wei-request
- name: ZodiacalReleasingResponse
  property_count: 11
  slug: openephemeris-com-zodiacal-releasing-response
jsonld:
- class_count: 120
  name: Openephemeris Com Context
  property_count: 467
  slug: openephemeris-com-context
layout: provider
modified: '2026-10-30'
name: openephemeris-com
nav: Providers
network: true
overview: 'openephemeris-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including ACG API, Agricultural API, API Metadata API, and 17 more. Tagged areas include Company, Astrology, Artificial Intelligence, Astronomy, and Data.


  The openephemeris-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  openephemeris-com''s developer surface includes support, changelog, getting-started guide, API reference, authentication, documentation, pricing, and 30 more developer resources.'
plans:
- name: openephemeris-com Plans Pricing
  plan_count: 2
  slug: openephemeris-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: openephemeris-com API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 3
  slug: openephemeris-com-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.03
  coverage:
    artifact_dirs: 34
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 76.7
    developer_ergonomics: 52.8
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openephemeris-com/openephemeris-com-2026-11-03T140639.png
security:
- kind: authentication
  name: openephemeris-com Authentication
  slug: openephemeris-com-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: openephemeris-com Domain Security
  slug: openephemeris-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: openephemeris-com Vulnerability Disclosure
  slug: openephemeris-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: openephemeris-com
tags:
- Company
- Astrology
- Artificial Intelligence
- Astronomy
- Data
website: https://openephemeris.com/
---
