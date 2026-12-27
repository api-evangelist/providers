---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://bliq.ai
- group: start
  title: ''
  type: SignUp
  url: https://bliq.ai/waitlist
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bliq.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bliq.ai/toc
- group: auth
  href: https://artifacts.apis.io/bliq/security/bliq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bliq-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bliq/terms/bliq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bliq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bliq/privacy/bliq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bliq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bliq/eligibility/bliq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bliq-eligibility.yml
created: '2026-07-17'
description: Bliq is a Berlin-based premium driverless-car subscription service rolling out across Europe. Instead of owning a car or paying per ride, members subscribe monthly to a private autonomous vehicle that Bliq charges, cleans, insures, maintains, and parks on their behalf. Cars are booked for time windows (hours or days) rather than single trips, every journey is remotely supervised by licensed local operators, and there is no surge pricing. Backed by Speedinvest, Bliq positions itself as "ownership without ownership." The company currently operates a consumer marketing site with early-access and waitlist flows and does not publish a public developer API, documentation, or SDKs.
image: https://framerusercontent.com/images/pwM3T0Cjmqt5REAb2uMMs73yFw.png
layout: provider
modified: '2026-07-18'
name: Bliq
nav: Providers
network: true
overview: 'Bliq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Autonomous Vehicles, Car Subscription, and Transportation.


  Bliq''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.7
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bliq/bliq-2026-07-25T203327.png
security:
- kind: domain-security
  name: Bliq Domain Security
  slug: bliq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bliq
tags:
- Company
- Mobility
- Autonomous Vehicles
- Car Subscription
- Transportation
- Automotive
- Berlin
- Europe
website: https://bliq.ai
---
