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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides a discovery platform for AI capabilities across AWS Marketplace and the Official MCP Registry. Allows searching, comparing, and evaluating AI offerings.
  name: xOmniMarket Catalog API
  slug: xomnimarket-catalog-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/xomnimarket-com/hosts/xomnimarket-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xomnimarket-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/xomnimarket-com/vendors/xomnimarket-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xomnimarket-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/xomnimarket-com/security/xomnimarket-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xomnimarket-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xomnimarket.com/
- group: docs
  title: ''
  type: Documentation
  url: https://xomnimarket.com/catalog/
- group: docs
  title: ''
  type: APIReference
  url: https://xomnimarket.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://xomnimarket.com/work-with-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xomnimarket.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xomnimarket.com/terms/
coverage:
  checked: '2026-11-29'
  detail: The provider's documentation pages are HTML without any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://xomnimarket.com/catalog/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: xOmniMarket provides a discovery platform for AI capabilities, offering a catalog of agents, tools, and automation products across AWS Marketplace and the Official MCP Registry. Users can search, compare, and evaluate AI offerings, access market intelligence, and build research workspaces. The service emphasizes source‑separated evidence and transparent provenance, supporting both product discovery and decision‑making workflows.
image: https://xomnimarket.com/assets/og-market.png
layout: provider
modified: '2026-11-28'
name: xOmniMarket
nav: Providers
network: true
overview: 'xOmniMarket is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketplace, Discovery, and Catalog.


  xOmniMarket''s developer surface includes documentation, API reference, getting-started guide, and 6 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 13.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.76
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
    developer_ergonomics: 24.4
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: xOmniMarket Domain Security
  slug: xomnimarket-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xomnimarket-com
tags:
- Company
- Artificial Intelligence
- Marketplace
- Discovery
- Catalog
website: https://xomnimarket.com/
---
