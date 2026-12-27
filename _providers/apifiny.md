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
  href: https://artifacts.apis.io/apifiny/hosts/apifiny-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apifiny-hosts.yml
- group: other
  href: https://artifacts.apis.io/apifiny/vendors/apifiny-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apifiny-vendors.yml
- group: build
  href: https://artifacts.apis.io/apifiny/packages/apifiny-packages.yml
  title: ''
  type: SDKs
  url: packages/apifiny-packages.yml
- group: build
  href: https://artifacts.apis.io/apifiny/packages/apifiny-packages.yml
  title: ''
  type: Packages
  url: packages/apifiny-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://doc.apifiny.com/
- group: auth
  href: https://artifacts.apis.io/apifiny/security/apifiny-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apifiny-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apifiny.com/
coverage:
  detail: Documentation endpoint returns only an anti-abuse JSON message, no OpenAPI or other spec.
  evidence:
  - status: 200
    url: https://doc.apifiny.com
  - status: 0
    url: https://api.apifiny.com/openapi.json
  - status: 404
    url: https://apifiny.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-25'
description: Apifiny provides liquidity and market making services for digital asset exchanges, offering a suite of APIs that enable trading, order management, and market data access. The company focuses on bridging traditional finance infrastructure with the crypto ecosystem, delivering robust, low-latency connectivity for institutional clients. Through partnerships with major exchanges, Apifiny facilitates seamless integration, risk management, and compliance tools, empowering firms to launch and operate digital asset markets efficiently.
layout: provider
modified: '2026-09-25'
name: Apifiny
nav: Providers
network: true
overview: 'Apifiny is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Market Making, Liquidity Provisioning, and Partner Platforms.


  Apifiny''s developer surface includes documentation and 6 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.6
      score: 2.1
      weight: 0.15
    base: 5.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apifiny/apifiny-2026-10-11T095925.png
security:
- kind: domain-security
  name: Apifiny Domain Security
  slug: apifiny-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: apifiny
tags:
- Market Making
- Liquidity Provisioning
- Partner Platforms
website: https://apifiny.com/
---
