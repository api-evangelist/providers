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
    consent_identity: signal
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
  href: https://artifacts.apis.io/vyne/security/vyne-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vyne-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.payvyne.com/
created: '2026-07-17'
description: Vyne was a London-based account-to-account (A2A) open banking payments platform, founded in 2019. It offered merchants real-time pay-by-bank payments, instant refunds, no-code payment links and verified payouts, built on open banking rails and real-time ACH networks with in-app biometric SCA across the UK and Europe. Vyne served retail, financial services and automotive merchants and won Best Open Banking Payments Project at the Open Banking Expo Awards 2023. In September 2024 Vyne was acquired by Dubai-based open banking platform Tarabut, and it wound down its UK operations effective 22 April 2025. The payvyne.com domain has since been repurposed to an unrelated site, and Vyne no longer operates a public developer portal, API reference or OpenAPI surface. This profile is retained as a historical record; there is no live API to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vyne.png
layout: provider
modified: '2026-07-21'
name: Vyne
nav: Providers
network: true
overview: Vyne is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Payments, Open Banking, and Account-to-Account.
random_paper: 10
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - mena
    - middle-east
    - united-kingdom-ireland
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vyne/vyne-2026-09-02T170342.png
security:
- kind: domain-security
  name: Vyne Domain Security
  slug: vyne-domain-security
  summary_line: TLSv1.3
slug: vyne
tags:
- Company
- Financial Services
- Payments
- Open Banking
- Account-to-Account
- Pay by Bank
- Fintech
- Acquired
- Defunct
website: https://www.payvyne.com/
---
