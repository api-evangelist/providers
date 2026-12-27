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
- description: Travel eSIM and mobile recharge API (no public machine-readable contract discovered)
  name: Slashtel API
  slug: slashtel-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/slashtel-com/plans/slashtel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slashtel-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/slashtel-com/llms/slashtel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slashtel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/slashtel-com/mcp/slashtel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/slashtel-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/slashtel-com/well-known/slashtel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slashtel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/slashtel-com/hosts/slashtel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slashtel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/slashtel-com/vendors/slashtel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slashtel-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/slashtel-com/security/slashtel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slashtel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slashtel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://slashtel.com/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slashtel.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://slashtel.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slashtel.com/terms
- group: auth
  title: ''
  type: TrustCenter
  url: https://slashtel.com/trust
coverage:
  checked: '2026-11-25'
  detail: Provider documentation is public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after probing common spec endpoints.
  evidence:
  - status: error
    url: https://api.slashtel.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Slashtel sells travel eSIMs and international mobile recharge, offering top‑up for prepaid numbers on 700+ carriers across 170+ countries. Customers can purchase eSIMs for 190+ destinations, manage plans via a web portal, and receive support through WhatsApp and email. The service is operated by Kael Tripton Ltd, a UK‑registered company headquartered in London.
image: https://slashtel.com/opengraph-image?5b07a06f9e099bfe
layout: provider
mcp_servers:
- description: Remote MCP server at slashtel.com.
  name: Slashtel MCP Server
  slug: slashtel-com-mcp-yml
modified: '2026-11-24'
name: Slashtel
nav: Providers
network: true
overview: 'Slashtel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, eSIM, Mobile Recharge, International, and Telecommunications.


  Slashtel''s developer surface includes documentation, support, and 11 more developer resources.'
plans:
- name: Slashtel Plans Pricing
  plan_count: 23
  slug: slashtel-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 20.4
      score: 12.2
      weight: 0.15
    base: 19.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - global
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Slashtel Domain Security
  slug: slashtel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slashtel-com
tags:
- Travel
- eSIM
- Mobile Recharge
- International
- Telecommunications
website: https://slashtel.com/
---
