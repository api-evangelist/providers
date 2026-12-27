---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MaxMind Agentic Access
  operation_count: 6
  slug: maxmind-agentic-access
  summary_line: 6 operations
api_count: 2
apis:
- baseURL: https://geoip.maxmind.com
  baseurl_source: declared
  description: City-level IP geolocation lookup with postal, subdivisions, and coordinates
  name: MaxMind GeoIP City API
  phrasing_intents:
  - id: getGeoIPCity
    intent: Look up city-level geolocation for an IP
    question: What city, postal code and metro code is an IP address in?
  phrasing_ops: 1
  slug: maxmind-geoip-city-api
- baseURL: https://geoip.maxmind.com
  baseurl_source: declared
  description: Country-level IP geolocation lookup
  name: MaxMind GeoIP Country API
  phrasing_intents:
  - id: getGeoIPCountry
    intent: Look up the country of an IP address
    question: Which country is a given IP address located in?
  phrasing_ops: 1
  slug: maxmind-geoip-country-api
- baseURL: https://geoip.maxmind.com
  baseurl_source: declared
  description: Most comprehensive IP data lookup including anonymizer/VPN/proxy detection, user type, static IP score, and connection details
  name: MaxMind GeoIP Insights API
  phrasing_intents:
  - id: getGeoIPInsights
    intent: Look up an IP address with full intelligence
    question: Is this IP address a VPN, proxy or Tor exit node?
  phrasing_ops: 1
  slug: maxmind-geoip-insights-api
- baseURL: https://minfraud.maxmind.com
  baseurl_source: contract
  description: Most detailed fraud scoring with component-level risk factor decomposition
  name: MaxMind minFraud Factors API
  phrasing_intents:
  - id: getMinFraudFactors
    intent: Get component-level fraud risk factors
    question: Which individual risk factors make up my transaction score?
  phrasing_ops: 1
  slug: maxmind-minfraud-factors-api
- baseURL: https://minfraud.maxmind.com
  baseurl_source: contract
  description: Extended fraud scoring with over 80 data points on IPs, emails, devices, and payment cards
  name: MaxMind minFraud Insights API
  phrasing_intents:
  - id: getMinFraudInsights
    intent: Score a transaction with IP and email risk reasons
    question: Can I get IP risk reasons explaining why a transaction scored high?
  phrasing_ops: 1
  slug: maxmind-minfraud-insights-api
- baseURL: https://minfraud.maxmind.com
  baseurl_source: contract
  description: Basic fraud scoring returning a single risk score (0-99) and IP risk score
  name: MaxMind minFraud Score API
  phrasing_intents:
  - id: getMinFraudScore
    intent: Score a transaction for fraud risk
    question: How risky is this transaction on a 0-99 scale?
  phrasing_ops: 1
  slug: maxmind-minfraud-score-api
artifact_total: 20
collections:
- collection_type: open
  name: MaxMind GeoIP Web Services GeoIP City API
  slug: open-maxmind-geoip-city-api
- collection_type: open
  name: MaxMind GeoIP Web Services GeoIP City GeoIP Country API
  slug: open-maxmind-geoip-country-api
- collection_type: open
  name: MaxMind GeoIP Web Services GeoIP City GeoIP Insights API
  slug: open-maxmind-geoip-insights-api
- collection_type: open
  name: MaxMind GeoIP Web Services GeoIP City minFraud Factors API
  slug: open-maxmind-minfraud-factors-api
- collection_type: open
  name: MaxMind GeoIP Web Services GeoIP City minFraud Insights API
  slug: open-maxmind-minfraud-insights-api
- collection_type: open
  name: MaxMind GeoIP Web Services GeoIP City minFraud Score API
  slug: open-maxmind-minfraud-score-api
common:
- group: other
  href: https://artifacts.apis.io/maxmind/capabilities/maxmind-capability-edges.yml
  title: MaxMind Business Capability Map
  type: CapabilityMap
  url: capabilities/maxmind-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/maxmind/agentic-access/maxmind-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maxmind-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/maxmind/security/maxmind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxmind-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/maxmind/authentication/maxmind-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maxmind-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.maxmind.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.maxmind.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/maxmind
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/maxmind
- group: company
  title: ''
  type: Blog
  url: https://blog.maxmind.com/
- group: company
  title: ''
  type: BlogFeed
  url: https://blog.maxmind.com/feed.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.maxmind.com/en/solutions/fraud-prevention/plans-pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.maxmind.com/
- group: other
  title: ''
  type: X
  url: https://x.com/maxmind
- group: commercial
  href: https://artifacts.apis.io/maxmind/plans/maxmind-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maxmind-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/maxmind/rate-limits/maxmind-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maxmind-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maxmind/finops/maxmind-finops.yml
  title: ''
  type: FinOps
  url: finops/maxmind-finops.yml
- group: design
  href: https://artifacts.apis.io/maxmind/json-ld/maxmind-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/maxmind-context.jsonld
- group: company
  href: https://artifacts.apis.io/maxmind/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
created: '2026-06-12'
description: MaxMind is an IP intelligence and fraud prevention company founded in 2002, serving over 100,000 businesses worldwide. Their GeoIP web services provide accurate IP geolocation data including country, city, ISP, organization, ASN, connection type, and VPN/proxy detection. Their minFraud services offer real-time transaction risk scoring using over 80 data points on IPs, email addresses, devices, and payment cards to help businesses detect and prevent fraud. MaxMind also offers downloadable GeoIP databases and the free GeoLite2 dataset for developers who prefer local lookups over API calls.
finops:
- has_sources: false
  method: generated
  name: MaxMind Finops
  primary_unit: ''
  service_category: ''
  slug: maxmind-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maxmind.png
jsonld:
- class_count: 0
  name: Maxmind Context
  property_count: 48
  slug: maxmind-context
layout: provider
modified: '2026-06-12'
name: MaxMind
nav: Providers
network: true
overview: 'MaxMind publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including GeoIP City API, GeoIP Country API, GeoIP Insights API, and 3 more. Tagged areas include IP Intelligence, Geolocation, Fraud Prevention, Risk Scoring, and VPN Detection.


  The MaxMind catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MaxMind''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: MaxMind Plans Pricing
  plan_count: 10
  slug: maxmind-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: MaxMind Rate Limits
  slug: maxmind-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: MaxMind API Rules
  rule_count: 66
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 3
  slug: maxmind-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.9
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 65.3
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/maxmind/maxmind-2026-06-20T185052.png
security:
- kind: authentication
  name: MaxMind Authentication
  slug: maxmind-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MaxMind Domain Security
  slug: maxmind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maxmind
tags:
- IP Intelligence
- Geolocation
- Fraud Prevention
- Risk Scoring
- VPN Detection
- Proxy Detection
- ISP Data
- GeoIP
website: https://www.maxmind.com/
---
