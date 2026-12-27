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
- group: company
  title: ''
  type: Blog
  url: https://solomontax.ai/blog/
- group: auth
  href: https://artifacts.apis.io/solomon/security/solomon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solomon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://solomontax.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://solomontax.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://solomontax.ai/privacy
- group: other
  href: https://artifacts.apis.io/solomon/privacy/solomon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solomon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/solomon/eligibility/solomon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/solomon-eligibility.yml
created: '2026-07-17'
description: Solomon (Solomon AI, solomontax.ai) is an agentic AI platform for tax preparation aimed at accounting firms, automating the preparation of review-ready individual 1040 returns for high-net-worth and ultra-high-net-worth clients. The system interprets K-1/K-3 footnotes, applies multi-state SALT rules to K-1s, reconciles rental and real estate investments, analyzes brokerage statements for foreign income, and produces workpapers and audit trails, positioning itself to replace legacy tools such as SurePrep and K1x. Backed by Bessemer Venture Partners. This profile was surfaced as a portfolio-company lead and enriched by the API Evangelist pipeline; the company publishes no public developer/API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/solomon.png
layout: provider
modified: '2026-10-06'
name: Solomon
nav: Providers
network: true
overview: 'Solomon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Tax, Accounting, and Fintech.


  Solomon''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 10.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.77
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/solomon/solomon-2026-09-02T160125.png
security:
- kind: domain-security
  name: Solomon Domain Security
  slug: solomon-domain-security
  summary_line: TLSv1.3 · DMARC
slug: solomon
tags:
- Company
- Artificial Intelligence
- Tax
- Accounting
- Fintech
- Automation
website: https://solomontax.ai/
---
