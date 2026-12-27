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
  href: https://artifacts.apis.io/seatti/security/seatti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seatti-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.seatti.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.seatti.co/preise
- group: company
  title: ''
  type: Blog
  url: https://www.seatti.co/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.seatti.co/request-pages/live-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.seatti.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seatti.co/legal/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.secfix.com/trust/seatti/
- group: commercial
  href: https://artifacts.apis.io/seatti/terms/seatti-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seatti-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seatti/privacy/seatti-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seatti-privacy-policy.yml
created: '2026-07-17'
description: Seatti is a hybrid-workplace management platform that helps organizations run desk, room, and parking booking, track real office occupancy and utilization without hardware sensors, manage visitor check-ins, and coordinate team presence. It integrates deeply with Microsoft Entra ID, Outlook, and Teams, and serves 100+ companies across 30+ countries including OSRAM, Sartorius, and IKB. Surfaced as a portfolio company of Partech (Applicative SaaS) and enriched in the API Evangelist network; no public developer API surface was found at enrichment time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seatti.png
layout: provider
modified: '2026-07-21'
name: Seatti
nav: Providers
network: true
overview: 'Seatti is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Applicative Saas, Hybrid Work, Workplace Management, and Desk Booking.


  Seatti''s developer surface includes pricing, engineering blog, signup flow, and 7 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 15.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.55
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seatti/seatti-2026-09-02T154645.png
security:
- kind: domain-security
  name: Seatti Domain Security
  slug: seatti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seatti
tags:
- Company
- Applicative Saas
- Hybrid Work
- Workplace Management
- Desk Booking
- Room Booking
- Space Management
- Occupancy Analytics
- Microsoft Teams
website: https://www.seatti.co/
---
