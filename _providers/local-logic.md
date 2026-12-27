---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for location intelligence — location scores, neighborhood profiles, geographies, points of interest, demographics, schools, value drivers, similar neighborhoods, location snapshot, market sta
  name: Local Logic API
  slug: local-logic-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://locallogic.co/feed/
- group: company
  title: ''
  type: Website
  url: https://locallogic.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.locallogic.co/
- group: operate
  title: ''
  type: Support
  url: https://support.locallogic.co/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://locallogic.co/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://locallogic.co/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://neighborhoodintel.locallogic.co/auth/signup
- group: start
  title: ''
  type: Login
  url: https://neighborhoodintel.locallogic.co/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://locallogic.co/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://locallogic.co/privacy-policy/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/LocalLogic
- group: auth
  href: https://artifacts.apis.io/local-logic/authentication/local-logic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/local-logic-authentication.yml
- group: agent
  href: https://artifacts.apis.io/local-logic/llms/local-logic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/local-logic-llms.txt
- group: auth
  href: https://artifacts.apis.io/local-logic/security/local-logic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/local-logic-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/local-logic/terms/local-logic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/local-logic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/local-logic/privacy/local-logic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/local-logic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/local-logic/eligibility/local-logic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/local-logic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/local-logic/ai-preferences/local-logic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/local-logic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/local-logic/data-license/local-logic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/local-logic-data-license.yml
created: '2026-07-17'
description: Local Logic is a location intelligence platform for real estate, founded in 2015, that turns 100B+ data points across 250 million addresses in the US and Canada into 18 proprietary location scores, points of interest, demographics, school ratings, market statistics, value drivers, and climate-risk signals. Its REST API at api.locallogic.co exposes Location Scores, Profiles, Geographies, Points of Interest, Demographics, Schools, Value Drivers, Similar Neighborhoods, Location Snapshot, Market Statistics, and Climate Risk endpoints to real estate brokerages, portals, lenders, and proptech platforms, authenticated with a client ID and secret.
image: https://locallogic.co/wp-content/uploads/2023/01/local-logic-logo.png
layout: provider
modified: '2026-10-06'
name: Local Logic
nav: Providers
network: true
overview: 'Local Logic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Location Intelligence, Real Estate, Geospatial, and Neighborhoods.


  Local Logic''s developer surface includes documentation, support, engineering blog, pricing, signup flow, GitHub presence, authentication, and 12 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.76
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 23.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/local-logic/local-logic-2026-07-25T225422.png
security:
- kind: authentication
  name: Local Logic Authentication
  slug: local-logic-authentication
  summary_line: clientCredentials · 1 scheme
- kind: domain-security
  name: Local Logic Domain Security
  slug: local-logic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: local-logic
tags:
- Company
- Location Intelligence
- Real Estate
- Geospatial
- Neighborhoods
- Demographics
- Points of Interest
- PropTech
- Climate Risk
- Location Scores
website: https://locallogic.co
---
