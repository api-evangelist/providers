---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: TradeBasis provides used-vehicle appraisal data via its API. Documentation is available on the pricing page.
  name: TradeBasis API
  slug: tradebasis-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/tradebasis-ca/plans/tradebasis-ca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradebasis-ca-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tradebasis-ca/llms/tradebasis-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradebasis-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/tradebasis-ca/mcp/tradebasis-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tradebasis-ca-mcp.yml
- group: other
  href: https://artifacts.apis.io/tradebasis-ca/hosts/tradebasis-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradebasis-ca-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tradebasis.ca/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tradebasis.ca/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tradebasis.ca/pricing
- group: auth
  href: https://artifacts.apis.io/tradebasis-ca/security/tradebasis-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradebasis-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradebasis.ca/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: failed
    url: https://api.tradebasis.ca/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TradeBasis provides used-vehicle appraisal software for Canadian car dealers. Their platform offers real-time Canadian wholesale and retail market data, mileage‑adjusted valuations, and inventory management tools. Dealers can quickly obtain VIN‑based price estimates, view competitor listings, and generate detailed appraisal reports, all without contracts or per‑appraisal fees.
image: https://tradebasis.ca/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at tradebasis.ca.
  name: TradeBasis MCP Server
  slug: tradebasis-ca-mcp-yml
modified: '2026-11-26'
name: TradeBasis
nav: Providers
network: true
overview: 'TradeBasis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Appraisal, Canadian, Software-as-a-Service, and Marketplace.


  TradeBasis'' developer surface includes pricing and 8 more developer resources.'
plans:
- name: TradeBasis Plans Pricing
  plan_count: 2
  slug: tradebasis-ca-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TradeBasis Domain Security
  slug: tradebasis-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tradebasis-ca
tags:
- Automotive
- Appraisal
- Canadian
- Software-as-a-Service
- Marketplace
website: https://tradebasis.ca/
---
