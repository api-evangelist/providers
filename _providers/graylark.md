---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/graylark/security/graylark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graylark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://graylark.io
- group: company
  title: ''
  type: Blog
  url: https://geospy.ai/blog
- group: start
  title: ''
  type: Login
  url: https://app.geospy.ai
- group: operate
  title: ''
  type: Support
  url: https://geospy.ai/#contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geospy.ai/inner-pages/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geospy.ai/inner-pages/privacy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://geospy.ai/inner-pages/aup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/89175350/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/graylark
- group: commercial
  href: https://artifacts.apis.io/graylark/terms/graylark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/graylark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/graylark/privacy/graylark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/graylark-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/graylark/eligibility/graylark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/graylark-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/graylark/ai-preferences/graylark-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/graylark-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/graylark/data-license/graylark-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/graylark-data-license.yml
created: '2026-07-17'
description: Graylark is an AI-powered geolocation intelligence company serving law enforcement, government, and enterprise customers. Its technology extracts location data from ordinary images at varying levels of precision, marketed under the GeoSpy brand (geospy.ai). The platform offers Global Search (1-50 km accuracy with worldwide coverage), Street Search (meter-level precision across 1,000+ cities), and Property Search (100+ million records for matching a scene to a specific structure). Graylark positions these capabilities for investigations, fraud detection, insurance validation, and journalistic verification of visual content. Access is gated to qualified government and enterprise organizations via a contact-sales/licensing model; the company publishes no public self-service API, developer documentation, SDKs, or OpenAPI at this time. Backed by General Catalyst.
image: https://framerusercontent.com/images/cnX8JUOQ3jFBFQBitJWMDJJ30.png
layout: provider
modified: '2026-07-19'
name: Graylark
nav: Providers
network: true
overview: 'Graylark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geolocation, Geospatial Intelligence, Artificial Intelligence, and Image Recognition.


  Graylark''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.65
      facet: regulatory
      mean: 13.3
      score: 9.0
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/graylark/graylark-2026-07-25T220259.png
security:
- kind: domain-security
  name: Graylark Domain Security
  slug: graylark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: graylark
tags:
- Company
- Geolocation
- Geospatial Intelligence
- Artificial Intelligence
- Image Recognition
- OSINT
- Law Enforcement
- Government
website: https://graylark.io
---
