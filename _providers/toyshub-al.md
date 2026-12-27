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
  band: agent-aware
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Toys Hub offering product catalog and order operations.
  name: Toys Hub API
  slug: toys-hub-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/toyshub-al/llms/toyshub-al-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toyshub-al-llms.txt
- group: agent
  href: https://artifacts.apis.io/toyshub-al/mcp/toyshub-al-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/toyshub-al-mcp.yml
- group: agent
  href: https://artifacts.apis.io/toyshub-al/well-known/toyshub-al-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toyshub-al-well-known.yml
- group: other
  href: https://artifacts.apis.io/toyshub-al/hosts/toyshub-al-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toyshub-al-hosts.yml
- group: other
  href: https://artifacts.apis.io/toyshub-al/vendors/toyshub-al-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toyshub-al-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toyshub.al/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toyshub.al/privacy
- group: auth
  href: https://artifacts.apis.io/toyshub-al/security/toyshub-al-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toyshub-al-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toyshub.al/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found; the only endpoint discovered is an MCP POST‑only URL returning 405 on GET.
  evidence:
  - status: 405
    url: https://toyshub.al/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Toys Hub is an online toy store based in Albania, offering a wide range of toys including water guns, RC vehicles, magnetic building blocks, and other recreational items. Customers can browse products by category, place orders online, and receive home delivery within 1–3 business days. The site provides multiple payment options such as cash on delivery and installment plans, and supports Albanian Lek (ALL) as the currency.
image: https://toyshub.al/uploads/share/store-sq-6f4851e40e.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at toyshub.al.
  name: Toys Hub MCP Server
  slug: toyshub-al-mcp-yml
modified: '2026-11-26'
name: Toys Hub
nav: Providers
network: true
overview: Toys Hub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Toys, E-Commerce, Albania, and Online Store.
random_paper: 32
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - albania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    mcp: first-party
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
  name: Toys Hub Domain Security
  slug: toyshub-al-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: toyshub-al
tags:
- Toys
- E-Commerce
- Albania
- Online Store
website: https://toyshub.al/
---
