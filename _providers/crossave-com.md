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
- description: Crossave provides e‑commerce aggregation APIs for price, shipping, duty and VAT calculations.
  name: Crossave API
  slug: crossave-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/crossave-com/llms/crossave-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crossave-com-llms.txt
- group: other
  href: https://artifacts.apis.io/crossave-com/hosts/crossave-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crossave-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/crossave-com/vendors/crossave-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crossave-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/crossave-com/security/crossave-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crossave-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crossave.com/
- group: docs
  title: ''
  type: Documentation
  url: https://crossave.com/en/guide
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crossave.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crossave.com/en/termini
coverage:
  checked: '2026-11-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: unreachable
    url: https://api.crossave.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: Crossave is an e‑commerce platform that aggregates product listings from multiple online marketplaces, providing price, shipping, duty and VAT calculations for collectors and shoppers. It offers detailed guides on collectibles, import duties, and currency conversion, helping users compare costs across borders and make informed purchasing decisions.
image: https://crossave.com/static/og-card.png
layout: provider
modified: '2026-11-04'
name: Crossave
nav: Providers
network: true
overview: 'Crossave is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Collectibles, Price Comparison, Import Duty, and International Shipping.


  Crossave''s developer surface includes documentation and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Crossave Domain Security
  slug: crossave-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: crossave-com
tags:
- E-Commerce
- Collectibles
- Price Comparison
- Import Duty
- International Shipping
website: https://crossave.com/
---
