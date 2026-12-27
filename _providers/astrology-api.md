---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: First-party hosted Model Context Protocol server exposing AstrologyAPI's calculation engine to LLM agents and IDEs. The provider advertises 109 tools spanning Vedic and Western astrology, configured w
  name: AstrologyAPI MCP Server
  slug: astrology-api-mcp
- baseURL: https://json.astrologyapi.com/v1
  baseurl_source: declared
  description: The Astrocartography API from Astrology API — 3 operation(s) for astrocartography.
  name: Astrology API Astrocartography API
  phrasing_intents:
  - id: acg_location_category
    intent: Map a life theme to its planets
    question: Which places on Earth amplify my career or money themes?
  - id: acg_planetary_line_category_planet
    intent: Get one planet's angle line
    question: Where on Earth is a specific planet on its Midheaven line?
  - id: acg_travel
    intent: Get all astrocartography lines for a map
    question: How do I draw a full astrocartography map with every planet's lines?
  phrasing_ops: 3
  slug: astrology-api-astrocartography-api
- baseURL: https://vision.astrologyapi.com/face-reading
  baseurl_source: contract
  description: The Face Reading API from Astrology API — 24 operation(s) for face reading.
  name: Astrology API Face Reading API
  phrasing_intents:
  - id: career
    intent: Read the career aspect of a face
    question: What does face reading say about a person's career path?
  - id: challenges
    intent: Read the challenges aspect of a face
    question: What challenges does face reading reveal about a person?
  - id: cheeks_and_cheekbones
    intent: Read the cheeks and cheekbones aspect of a face
    question: What do the cheeks and cheekbones say about a person's face?
  - id: chin_and_jaw
    intent: Read the chin and jaw aspect of a face
    question: What does the chin and jaw shape reveal about a person?
  - id: ears
    intent: Read the ears aspect of a face
    question: What does face reading say about a person's ears?
  - id: eyes
    intent: Read the eyes aspect of a face
    question: What do the eyes reveal about a person's face?
  - id: face_outline
    intent: Read the face outline aspect of a face
    question: What does the face outline shape say about a person?
  - id: facial_hair
    intent: Read the facial hair aspect of a face
    question: What does facial hair shape reveal about a person?
  phrasing_ops: 24
  slug: astrology-api-face-reading-api
- baseURL: https://json.astrologyapi.com/v1
  baseurl_source: declared
  description: The Human Design API from Astrology API — 5 operation(s) for human design.
  name: Astrology API Human Design API
  phrasing_intents:
  - id: human_design
    intent: Build a Human Design bodygraph from birth data
    question: How do I generate a full Human Design bodygraph from a birth date and time?
  - id: human_design_analysis
    intent: Summarize a Human Design chart in plain blocks
    question: Can I get a concise summary of a Human Design chart in plain blocks?
  - id: human_design_chart_data
    intent: Get detailed Human Design chart data
    question: Can I get the computed chart data behind a Human Design chart?
  - id: human_design_chart_interpretation
    intent: Interpret a Human Design chart
    question: What does a Human Design chart interpretation say about a person?
  - id: human_design_traits_interpretation
    intent: Interpret Human Design traits
    question: What do the individual traits in a Human Design chart mean?
  phrasing_ops: 5
  slug: astrology-api-human-design-api
- baseURL: https://json.astrologyapi.com/v1
  baseurl_source: declared
  description: The Palm Reading API from Astrology API — 18 operation(s) for palm reading.
  name: Astrology API Palm Reading API
  phrasing_intents:
  - id: palm_scanner_basic_palmistry_basic_post
    intent: Get a basic palm reading from an image
    question: How do I get a quick palm reading from a photo URL?
  - id: palm_scanner_palmistry_get_palm_id_post
    intent: Save a professional palm reading
    question: How do I save a palm reading so I can analyze its lines later?
  - id: get_hand_type_palmistry_hand_type_post
    intent: Get the hand type for a palm reading
    question: What hand type does a palm reading have?
  - id: get_fingers_palmistry_fingers_post
    intent: Analyze the fingers of a palm reading
    question: What do the finger lines on a palm say about a person?
  - id: get_major_lines_palmistry_major_lines_post
    intent: Analyze the major lines of a palm reading
    question: What do the major lines on a palm reveal?
  - id: get_mounts_palmistry_mounts_post
    intent: Analyze the mounts of a palm reading
    question: Which mounts are strong or weak on a palm?
  - id: get_special_features_palmistry_special_features_post
    intent: Analyze special features of a palm reading
    question: What special features like birthmarks or lines does a palm have?
  - id: get_minor_lines_palmistry_minor_lines_post
    intent: Analyze the minor lines of a palm reading
    question: What do the minor lines on a palm say?
  phrasing_ops: 19
  slug: astrology-api-palm-reading-api
- baseURL: https://json.astrologyapi.com/v1
  baseurl_source: declared
  description: The Palmistry Service API API from Astrology API — 1 operation(s) for palmistry service api.
  name: Astrology API Palmistry Service API
  phrasing_intents:
  - id: read_root__get
    intent: Read the palmistry service root
    question: What does the palmistry service return at its root?
  phrasing_ops: 1
  slug: astrology-api-palmistry-service-api-api
- baseURL: https://pdf.astrologyapi.com/v1
  baseurl_source: contract
  description: The PDF Reports API from Astrology API — 12 operation(s) for pdf reports.
  name: Astrology API PDF Reports API
  phrasing_intents:
  - id: basic_gemstone_report_pdf
    intent: Generate a gemstone report PDF
    question: How do I generate a gemstone compatibility report as a white-labeled PDF?
  - id: basic_horoscope_pdf
    intent: Generate a basic horoscope PDF
    question: How do I turn my horoscope into a white-labeled PDF for a client?
  - id: life_forecast_report_tropical
    intent: Generate a life forecast report PDF
    question: How do I generate a life forecast report for a client?
  - id: match_making_pdf
    intent: Generate a match-making PDF report
    question: How do I generate a match-making compatibility PDF from two birth charts?
  - id: mini_horoscope_pdf
    intent: Generate a mini Kundli PDF
    question: Can I generate a compact astrology summary PDF for a short reading?
  - id: natal_horoscope_report_tropical
    intent: Generate a natal chart PDF report
    question: How do I generate a natal chart report for a client?
  - id: pro_horoscope_pdf
    intent: Generate a professional horoscope PDF
    question: Can I generate a professional horoscope PDF without the client's name?
  - id: pro_numerology_report
    intent: Generate a pro numerology report PDF
    question: How do I generate a professional numerology report as a white-labeled PDF?
  phrasing_ops: 12
  slug: astrology-api-pdf-reports-api
- baseURL: https://json.astrologyapi.com/v1
  baseurl_source: declared
  description: The Prediction API from Astrology API — 3 operation(s) for prediction.
  name: Astrology API Prediction API
  phrasing_intents:
  - id: predict_base64_predict_post
    intent: Predict a palm reading from a base64 image
    question: Can I send a palm image as base64 and get a palm reading?
  - id: api_predict_url_api_predict_post
    intent: Get a palm reading for an image URL
    question: Can I send a palm photo link and get a reading?
  - id: api_processed_palm_palmistry_get_palm_image_post
    intent: Get a processed palm image
    question: Can I retrieve a palm image I already processed?
  phrasing_ops: 3
  slug: astrology-api-prediction-api
- baseURL: https://json.astrologyapi.com/v1
  baseurl_source: declared
  description: The Vedic Astrology API from Astrology API — 99 operation(s) for vedic astrology.
  name: Astrology API Vedic Astrology API
  phrasing_intents:
  - id: advanced_panchang
    intent: Get a detailed panchang for a date and time
    question: What are the tithi, nakshatra and yoga for a given date and time?
  - id: advanced_panchang_sunrise
    intent: Get an advanced panchang with sunrise details
    question: Can I get the sunrise time for a date and time in a panchang?
  - id: astro_details
    intent: Get full astrological details for a birth time
    question: What are the full planetary positions and ascendant for a birth time?
  - id: ayanamsha
    intent: Calculate the ayanamsha for a birth time
    question: What ayanamsha value should I use for a birth time?
  - id: basic_gem_suggestion
    intent: Get basic gemstone suggestions for a birth time
    question: Which gemstone is recommended for a given birth time?
  - id: basic_panchang
    intent: Get a basic panchang for a date and time
    question: What planetary positions are current for a given day and time?
  - id: basic_panchang_sunrise
    intent: Get the panchang for sunrise
    question: How do I get the panchang for a sunrise?
  - id: bhav_madhya
    intent: Calculate bhav-madhya for a birth time
    question: What is the bhav-madhya for a given birth time?
  phrasing_ops: 99
  slug: astrology-api-vedic-astrology-api
- baseURL: https://json.astrologyapi.com/v1
  baseurl_source: declared
  description: The Western Astrology API from Astrology API — 51 operation(s) for western astrology.
  name: Astrology API Western Astrology API
  phrasing_intents:
  - id: challenge_numbers
    intent: Calculate a person's challenge numbers
    question: What challenge numbers does a person have based on their full name and birth date?
  - id: chinese_year_forecast
    intent: Forecast the Chinese zodiac year ahead
    question: What does the Chinese zodiac say about a person's year ahead?
  - id: chinese_zodiac
    intent: Find a person's Chinese zodiac sign
    question: Which Chinese zodiac animal does a person born on a given date belong to?
  - id: composite_horoscope
    intent: Generate a composite horoscope for two people
    question: What does a composite horoscope say about a relationship between two people?
  - id: expression_number
    intent: Calculate a person's expression number
    question: What is a person's expression number from their name and birth date?
  - id: friendship_report_tropical
    intent: Get a tropical friendship report
    question: What does a tropical friendship report say about someone's friendship style?
  - id: general_ascendant_report_tropical
    intent: Report the ascendant sign for a birth time
    question: What is a person's ascendant sign at birth?
  - id: general_house_report_tropical_planetName
    intent: Report a planet's house placement
    question: Which house is a given planet in for a birth time?
  phrasing_ops: 51
  slug: astrology-api-western-astrology-api
- baseURL: https://mcp.astrologyapi.com/mcp
  baseurl_source: declared
  description: The Compatibility API from Astrology API — 4 operation(s) for compatibility.
  name: Astrology API Compatibility API
  phrasing_intents:
  - id: get_compatibility_id_palmistry_get_compatibility_id_post
    intent: Get a compatibility id from two palms
    question: How do I get a compatibility id from two people's palm images?
  - id: get_compatibility_connection_palmistry_compatibility_connection_post
    intent: Get connection scores for a compatibility id
    question: How well do two people connect emotionally and communicate?
  - id: get_compatibility_life_palmistry_compatibility_life_post
    intent: Get life compatibility and marriage potential
    question: Will two people stay together long-term and share life goals?
  - id: get_compatibility_guidance_palmistry_compatibility_guidance_post
    intent: Get compatibility advice and strengths
    question: What are the strengths and growth areas of a relationship?
  phrasing_ops: 4
  slug: astrology-api-compatibility-api
- baseURL: https://mcp.astrologyapi.com/mcp
  baseurl_source: declared
  description: The Compatibility Report API from Astrology API — 1 operation(s) for compatibility report.
  name: Astrology API Compatibility Report API
  phrasing_intents:
  - id: get_compatibility_report_endpoint_palmistry_compatibility_report_post
    intent: Get a couple's compatibility report
    question: How do I get a compatibility report for two people from their palm readings?
  phrasing_ops: 1
  slug: astrology-api-compatibility-report-api
- baseURL: https://mcp.astrologyapi.com/mcp
  baseurl_source: declared
  description: The Palm Query API from Astrology API — 1 operation(s) for palm query.
  name: Astrology API Palm Query API
  phrasing_intents:
  - id: palm_query_palmistry_palm_query_post
    intent: Answer a life question from a palm
    question: Can my palm tell me whether I'll get a promotion this year?
  phrasing_ops: 1
  slug: astrology-api-palm-query-api
- baseURL: https://mcp.astrologyapi.com/mcp
  baseurl_source: declared
  description: The Palm Report API from Astrology API — 1 operation(s) for palm report.
  name: Astrology API Palm Report API
  phrasing_intents:
  - id: get_palm_report_endpoint_palmistry_palm_report_post
    intent: Request a palm reading report
    question: How do I get a full palm reading report as a PDF?
  phrasing_ops: 1
  slug: astrology-api-palm-report-api
- baseURL: https://mcp.astrologyapi.com/mcp
  baseurl_source: declared
  description: The Report Status API from Astrology API — 1 operation(s) for report status.
  name: Astrology API Report Status API
  phrasing_intents:
  - id: get_report_status_endpoint_palmistry_report_status_post
    intent: Check a palmistry report's status
    question: Has my palmistry report been generated yet?
  phrasing_ops: 1
  slug: astrology-api-report-status-api
artifact_total: 43
asyncapis:
- description: ''
  name: Astrology Api Webhooks
  slug: astrology-api-webhooks
collections:
- collection_type: postman
  name: Astrocartography Collection
  slug: postman-ACG
- collection_type: postman
  name: Human Design APIs Collection
  slug: postman-HD_Collection
- collection_type: open
  name: API Collection
  slug: open-astrology-api
common:
- group: other
  href: https://artifacts.apis.io/astrology-api/overlays/astrology-api-json-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/astrology-api-json-overlay.yaml
- group: other
  href: https://artifacts.apis.io/astrology-api/overlays/astrology-api-pdf-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/astrology-api-pdf-overlay.yaml
- group: other
  href: https://artifacts.apis.io/astrology-api/overlays/astrology-api-palmistry-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/astrology-api-palmistry-overlay.yaml
- group: other
  href: https://artifacts.apis.io/astrology-api/overlays/astrology-api-face-reading-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/astrology-api-face-reading-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.astrologyapi.com/
- group: start
  title: Developer Hub
  type: DeveloperPortal
  url: https://astrologyapi.com/developers/v1
- group: docs
  title: Documentation
  type: Documentation
  url: https://astrologyapi.com/docs
- group: docs
  title: API Reference
  type: APIReference
  url: https://astrologyapi.com/developers/v1/api-reference
- group: docs
  title: Guides & Tutorials
  type: Documentation
  url: https://astrologyapi.com/developers/v1/guides
- group: start
  title: Quick Start
  type: GettingStarted
  url: https://astrologyapi.com/developers/v1/quick-start
- group: start
  title: Sign Up — 150 free credits
  type: SignUp
  url: https://astrologyapi.com/signup
- group: start
  title: Sign In
  type: Login
  url: https://astrologyapi.com/login
- group: commercial
  title: Pricing
  type: Pricing
  url: https://astrologyapi.com/pricing
- group: operate
  title: Contact Support
  type: Support
  url: https://astrologyapi.com/contact
- group: operate
  title: FAQ
  type: HelpCenter
  url: https://www.astrologyapi.com/faq
- group: company
  title: Blog
  type: Blog
  url: https://astrologyapi.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/astrologyapi
- group: build
  title: Postman Collections
  type: Postman
  url: https://astrologyapi.com/developers/v1/postman-collection
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://astrologyapi.com/legal/terms-service
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://astrologyapi.com/legal/privacy-policy
- group: operate
  title: API Status
  type: StatusPage
  url: https://www.astrologyapi.com/api-status
- group: operate
  title: Change Log
  type: ChangeLog
  url: https://astrologyapi.com/developers/v1/change-log
- group: operate
  href: https://artifacts.apis.io/astrology-api/changelog/astrology-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/astrology-api-changelog.yml
- group: design
  href: https://artifacts.apis.io/astrology-api/lifecycle/astrology-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/astrology-api-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/astrology-api/packages/astrology-api-packages.yml
  title: ''
  type: SDKs
  url: packages/astrology-api-packages.yml
- group: build
  href: https://artifacts.apis.io/astrology-api/packages/astrology-api-packages.yml
  title: ''
  type: Packages
  url: packages/astrology-api-packages.yml
- group: agent
  href: https://artifacts.apis.io/astrology-api/mcp/astrology-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/astrology-api-mcp.yml
- group: build
  href: https://artifacts.apis.io/astrology-api/mcp/astrology-api-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/astrology-api-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/astrology-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/astrology-api/llms/astrology-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/astrology-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/astrology-api/well-known/astrology-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/astrology-api-well-known.yml
- group: auth
  href: https://artifacts.apis.io/astrology-api/authentication/astrology-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/astrology-api-authentication.yml
- group: auth
  href: https://artifacts.apis.io/astrology-api/scopes/astrology-api-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/astrology-api-scopes.yml
- group: design
  href: https://artifacts.apis.io/astrology-api/conventions/astrology-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/astrology-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/astrology-api/errors/astrology-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/astrology-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/astrology-api/conformance/astrology-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/astrology-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/astrology-api/data-model/astrology-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/astrology-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/astrology-api/components/astrology-api-components.yml
  title: ''
  type: Components
  url: components/astrology-api-components.yml
- group: start
  href: https://artifacts.apis.io/astrology-api/sandbox/astrology-api-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/astrology-api-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/astrology-api/plans/astrology-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/astrology-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/astrology-api/rate-limits/astrology-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/astrology-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/astrology-api/finops/astrology-api-finops.yml
  title: ''
  type: FinOps
  url: finops/astrology-api-finops.yml
- group: auth
  href: https://artifacts.apis.io/astrology-api/security/astrology-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astrology-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/astrology-api/security/astrology-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/astrology-api-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/astrology-api/terms/astrology-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astrology-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astrology-api/privacy/astrology-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astrology-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astrology-api/eligibility/astrology-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astrology-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/astrology-api/ai-preferences/astrology-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/astrology-api-ai-preferences.yml
created: '2025-01-07'
description: AstrologyAPI (astrologyapi.com) is a developer-first astrology calculation platform, in production since 2013, providing 300+ REST endpoints across Vedic (Jyotish) and Western traditions under a single API key. Coverage includes Kundli and divisional charts, Vimshottari and Yogini dashas, KP sub-lords, Lal Kitab, Varshaphal, Shadbala and Bhavabala strength scoring, panchang and muhurta, Ashtakoot and Dashakoot matchmaking, natal, synastry, composite and solar-return charts, transits, AstroCartoGraphy, Human Design, numerology, tarot, palmistry and face reading, plus multi-language horoscope content feeds and white-labeled PDF report generation. The platform also runs a hosted MCP server exposing its calculation tools to LLM agents, and a chart-grounded AI chat product. Billing is a pay-as-you-go credit wallet in INR with optional suite subscriptions.
features:
- description: Vedic astrology data including birth chart basics, horoscope dosha analysis, yearly predictions (Varshaphal), daily nakshatra forecasts, and panchang (Hindu almanac) data.
  name: Indian (Vedic) Astrology
- description: Western astrology data including birth chart basics, numerology, synastry (relationship analysis), moon phases, planetary transits, and zodiac compatibility.
  name: Western Astrology
- description: Daily, weekly, and monthly horoscope predictions for all sun signs in both Western and Vedic astrology traditions.
  name: Horoscope Predictions
- description: General tarot card readings and yes/no tarot predictions for integrating tarot functionality into applications.
  name: Tarot API
- description: Generate detailed PDF horoscope reports in five types covering both Western and Indian astrology formats for end-user delivery.
  name: PDF Report Generation
finops:
- has_sources: true
  method: derived
  name: Astrology API Finops
  primary_unit: report
  service_category: ''
  slug: astrology-api-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/astrology-api.png
integrations:
- description: Official Postman collection available for testing Astrology API endpoints before integration.
  name: Postman Collection
- description: Language-specific SDK downloads available for easier integration with the Astrology API.
  name: SDK Downloads
layout: provider
mcp_servers:
- description: AstrologyAPI operates a first-party hosted MCP server that exposes its astrology calculation engine to LLM agents and IDEs. The endpoint, the header name and the tool count below are quoted from the p
  name: AstrologyAPI MCP Server
  slug: astrologyapi-mcp-server
modified: '2026-09-07'
name: Astrology API
nav: Providers
network: true
overview: 'Astrology API publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Astrocartography API, Face Reading API, Human Design API, and 12 more. Tagged areas include Astrology, Horoscopes, Zodiac, Vedic Astrology, and Western Astrology.


  The Astrology API catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Astrology API''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, support, engineering blog, and 41 more developer resources.'
plans:
- name: Astrology API Plans Pricing
  plan_count: 11
  slug: astrology-api-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Astrology API Rate Limits
  slug: astrology-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Astrology API API Rules
  rule_count: 65
  severity_counts:
    error: 51
    hint: 0
    info: 5
    warn: 9
  slug: astrology-api-rules
scopes:
- name: Astrology API Scopes
  scope_count: 1
  slug: astrology-api-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 65.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.81
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 56.4
    developer_ergonomics: 76.2
    discoverability: 80.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.8
  provenance:
    conformance: first-party
    contracts:
      callable: 42.9
      derived: 0
      marker_coverage: 57.1
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/astrology-api/astrology-api-2026-06-20T172511.png
security:
- kind: authentication
  name: Astrology API Authentication
  slug: astrology-api-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Astrology API Domain Security
  slug: astrology-api-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Astrology API Vulnerability Disclosure
  slug: astrology-api-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 5
skills:
- name: astrology-api-daily-horoscope
  slug: astrology-api-daily-horoscope
  url: https://artifacts.apis.io/astrology-api/skills/astrology-api-daily-horoscope.md
- name: astrology-api-kundli-matching
  slug: astrology-api-kundli-matching
  url: https://artifacts.apis.io/astrology-api/skills/astrology-api-kundli-matching.md
- name: astrology-api-pdf-reports
  slug: astrology-api-pdf-reports
  url: https://artifacts.apis.io/astrology-api/skills/astrology-api-pdf-reports.md
- name: astrology-api-vedic-kundli
  slug: astrology-api-vedic-kundli
  url: https://artifacts.apis.io/astrology-api/skills/astrology-api-vedic-kundli.md
- name: astrology-api-western-natal
  slug: astrology-api-western-natal
  url: https://artifacts.apis.io/astrology-api/skills/astrology-api-western-natal.md
slug: astrology-api
tags:
- Astrology
- Horoscopes
- Zodiac
- Vedic Astrology
- Western Astrology
- Kundli
- Panchang
- Numerology
- Tarot
- Palmistry
- Human Design
- Astrocartography
- PDF Reports
- MCP
- Ephemeris
use_cases:
- description: Developers build mobile and web astrology applications integrating daily horoscopes, birth charts, and compatibility analysis.
  name: Astrology App Development
- description: Content websites add personalized horoscope sections using the Astrology API's daily and monthly prediction endpoints.
  name: Horoscope Website Integration
- description: Astrology consultation platforms use the Vedic API for birth chart calculations and panchang data to support professional astrologers.
  name: Vedic Consultation Platforms
website: https://www.astrologyapi.com/
---
