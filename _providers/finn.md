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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/finn/security/finn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/finn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/finn/security/finn-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/finn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/finn/security/finn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.finn.com/
- group: company
  title: ''
  type: Blog
  url: https://www.finn.com/en-DE/blog
- group: company
  title: ''
  type: About
  url: https://www.finn.com/de-DE/about-us
- group: operate
  title: ''
  type: Support
  url: https://support.finn.com/hc/de-de
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.finn.com/de-DE/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finn.com/de-DE/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/finn-auto
- group: agent
  href: https://artifacts.apis.io/finn/well-known/finn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finn-well-known.yml
- group: auth
  href: https://artifacts.apis.io/finn/well-known/finn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finn-security.txt
- group: commercial
  href: https://artifacts.apis.io/finn/terms/finn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finn/privacy/finn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finn/eligibility/finn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finn-eligibility.yml
created: '2026-07-17'
description: FINN (finn.com) is a Munich-based consumer car-subscription service that lets individuals and businesses lease a car on a flexible monthly subscription, with insurance, maintenance, registration, taxes, and roadside assistance bundled into one all-inclusive price. Subscribers pick from more than twenty vehicle brands on terms from six to twenty-four months, and the company also runs a fleet/business offering. Backed by HV Capital, FINN operates in Germany, the United States, and other European markets. FINN is a consumer, direct-to-customer business with no public developer API or partner API program surfaced at this time; this profile captures its public web, security, and legal surface for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/finn.png
layout: provider
modified: '2026-07-19'
name: Finn
nav: Providers
network: true
overview: 'Finn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Automotive, Car Subscription, and Mobility.


  Finn''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finn/finn-2026-07-25T214536.png
security:
- kind: domain-security
  name: Finn Domain Security
  slug: finn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Finn Vulnerability Disclosure
  slug: finn-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: finn
tags:
- Company
- Consumer
- Automotive
- Car Subscription
- Mobility
- Leasing
- Fleet Management
website: https://www.finn.com/
---
