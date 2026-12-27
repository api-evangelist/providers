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
api_count: 1
apis:
- description: Nymbus Connect is the integration layer of the Nymbus platform — a modern RESTful API for direct product and data access, a client/partner developer portal with a secure compliant sandbox, real-time K
  name: Nymbus Connect
  slug: nymbus-connect
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://nymbus.com/
- group: company
  title: ''
  type: Blog
  url: https://nymbus.com/insights/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nymbus.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://client.nymbus.com/
- group: auth
  href: https://artifacts.apis.io/nymbus/security/nymbus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nymbus-domain-security.yml
- group: other
  href: https://artifacts.apis.io/nymbus/privacy/nymbus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nymbus-privacy-policy.yml
created: '2026-07-17'
description: Nymbus is a Jacksonville, Florida-based fintech software provider delivering cloud-based core banking, digital banking, and account onboarding technology to community banks and credit unions. Its Nymbus Connect product exposes a modern RESTful API layer alongside a client- and partner-facing developer portal, a secure sandbox environment, real-time Kafka event streaming (event-driven architecture), and an AWS-based data lake and Redshift data warehouse for reporting and analytics. Nymbus is backed by Insight Partners. The public developer portal and API reference are gated to authenticated clients and partners, so no public OpenAPI specification is available at this time.
image: https://www.nymbus.com/assets/images/logo.min.svg
layout: provider
modified: '2026-07-20'
name: Nymbus
nav: Providers
network: true
overview: 'Nymbus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Core Banking, Fintech, and Financial Services.


  Nymbus'' developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    base: 10.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.19
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nymbus/nymbus-2026-08-07T185832.png
security:
- kind: domain-security
  name: Nymbus Domain Security
  slug: nymbus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nymbus
tags:
- Company
- Banking
- Core Banking
- Fintech
- Financial Services
- Banking as a Service
- Digital Banking
website: https://nymbus.com/
---
