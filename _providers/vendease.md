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
  href: https://artifacts.apis.io/vendease/security/vendease-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vendease-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vendease.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vendease
- group: docs
  title: Vendease Engineering Handover (public MkDocs)
  type: Documentation
  url: https://vendease.github.io/vendease-docs/
- group: build
  href: https://artifacts.apis.io/vendease/packages/vendease-packages.yml
  title: ''
  type: Packages
  url: packages/vendease-packages.yml
- group: agent
  href: https://artifacts.apis.io/vendease/llms/vendease-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vendease-llms.txt
created: '2026-07-17'
description: Vendease is a Nigerian B2B food procurement platform (founded 2020, Y Combinator W21, backed by Partech Africa and TLcom) that helps restaurants, hotels, and other food businesses buy fresh and processed food supplies, offering Buy Now, Pay Later financing, supplier consolidation, cold-chain logistics, and 24-hour delivery in Lagos. Vendease publishes no public developer API or SDKs; its procurement, payments, inventory, and tenant management service APIs are internal-only, though its engineering handover documentation is publicly available on GitHub.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vendease.png
layout: provider
modified: '2026-07-21'
name: Vendease
nav: Providers
network: true
overview: 'Vendease is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Food, Procurement, and Food Tech.


  Vendease''s developer surface includes documentation and 5 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.2
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vendease/vendease-2026-09-02T165650.png
security:
- kind: domain-security
  name: Vendease Domain Security
  slug: vendease-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: vendease
tags:
- Company
- Marketplace
- Food
- Procurement
- Food Tech
- Buy Now Pay Later
- Logistics
- Nigeria
- Africa
website: https://vendease.com/
---
