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
  href: https://artifacts.apis.io/aquishair/hosts/aquishair-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aquishair-hosts.yml
- group: other
  href: https://artifacts.apis.io/aquishair/vendors/aquishair-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aquishair-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aquishair.co.uk/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aquishair.co.uk/pages/privacy-policy-1
- group: company
  title: ''
  type: Newsroom
  url: https://aquishair.co.uk/pages/press
- group: auth
  href: https://artifacts.apis.io/aquishair/security/aquishair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aquishair-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aquishair.co.uk
- group: commercial
  href: https://artifacts.apis.io/aquishair/terms/aquishair-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aquishair-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aquishair/privacy/aquishair-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aquishair-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aquishair/eligibility/aquishair-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aquishair-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aquishair/ai-preferences/aquishair-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aquishair-ai-preferences.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://equityzen.com/company/aquishair
  reason: no-developer-program
  state: none
created: '2026-09-25'
description: Aquishair is a UK‑based brand that designs and sells premium hair towels, turbans and related hair‑care accessories. Their products focus on quick drying, softness and style, marketed toward women seeking convenient, high‑quality hair solutions. The company emphasizes natural materials and scientific formulation, offering a range that includes the popular Lisse Dair hair turban and other innovative hair‑care items. Aquishair operates an online store and provides detailed product information, brand story, and support through its website.
layout: provider
modified: '2026-09-25'
name: Aquishair
nav: Providers
network: true
overview: Aquishair is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hair Care, E-Commerce, United Kingdom, and Consumer Goods.
random_paper: 7
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 10.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aquishair/aquishair-2026-10-11T100120.png
security:
- kind: domain-security
  name: Aquishair Domain Security
  slug: aquishair-domain-security
  summary_line: TLSv1.3
slug: aquishair
tags:
- Company
- Hair Care
- E-Commerce
- United Kingdom
- Consumer Goods
website: https://aquishair.co.uk
---
