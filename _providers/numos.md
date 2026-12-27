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
  href: https://artifacts.apis.io/numos/security/numos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://numos.ai/
- group: start
  title: ''
  type: Login
  url: https://app.numosai.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://numos.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.numos.ai/
- group: auth
  href: https://artifacts.apis.io/numos/security/numos-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/numos-trust-center.yml
- group: other
  href: https://artifacts.apis.io/numos/privacy/numos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/numos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/numos/compliance/numos-compliance.yml
  title: ''
  type: Attestations
  url: compliance/numos-compliance.yml
created: '2026-07-17'
description: Numos is an AI agent platform that automates accounting and financial planning & analysis (FP&A) workflows for finance teams. It layers above existing ERPs with "zero disruption to your current architecture" and learns a company's accounting policies and entity structures to run strategic FP&A and variance analysis, continuous month-end close, accounts payable orchestration, and accounts receivable / revenue recognition. Numos is headquartered in San Mateo, California and is backed by General Catalyst. Its product is delivered as a hosted web application (app.numosai.com); the company exposes no public developer API, documentation, or developer portal at this time. This profile was surfaced from the General Catalyst portfolio and enriched from Numos's public web surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/numos.png
layout: provider
modified: '2026-07-20'
name: Numos
nav: Providers
network: true
overview: Numos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Accounting, and Finance.
random_paper: 2
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.92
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
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/numos/numos-2026-08-07T185740.png
security:
- kind: domain-security
  name: Numos Domain Security
  slug: numos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Numos Trust Center
  slug: numos-trust-center
  summary_line: trust center published
slug: numos
tags:
- Company
- Artificial Intelligence
- AI Agents
- Accounting
- Finance
- FP&A
- Fintech
- Automation
- ERP
website: https://numos.ai/
---
