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
- group: other
  href: https://artifacts.apis.io/bondevalue/hosts/bondevalue-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bondevalue-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bondblox.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bondblox.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://bondblox.com/news
- group: auth
  href: https://artifacts.apis.io/bondevalue/security/bondevalue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bondevalue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bondblox.com
- group: commercial
  href: https://artifacts.apis.io/bondevalue/terms/bondevalue-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bondevalue-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bondevalue/eligibility/bondevalue-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bondevalue-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bondevalue/ai-preferences/bondevalue-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bondevalue-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bondevalue/data-license/bondevalue-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bondevalue-data-license.yml
coverage:
  checked: '2026-10-02'
  detail: OpenAPI spec at https://api.bondblox.com/openapi.json requires authentication (403 Missing Authentication Token).
  evidence:
  - status: 403
    url: https://api.bondblox.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-10-02'
description: Bondevalue provides a digital platform for tracking and trading bonds, offering curated bond portfolios, market data, and trading tools to investors. The service is regulated by the Monetary Authority of Singapore as a Recognised Market Operator, delivering transparent bond pricing and portfolio management through its BondbloX platform.
image: https://d1j8yrnro58sx2.cloudfront.net/logo-200x200-oneline.jpg
layout: provider
modified: '2026-10-02'
name: Bondevalue
nav: Providers
network: true
overview: Bondevalue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Bonds, Investment, Platform, and Singapore.
random_paper: 21
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.23
  coverage:
    artifact_dirs: 10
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bondevalue Domain Security
  slug: bondevalue-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bondevalue
tags:
- Fintech
- Bonds
- Investment
- Platform
- Singapore
website: https://bondblox.com
---
