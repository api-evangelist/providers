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
    agent_skills: documented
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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/maplev-ca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/maplev-ca/llms/maplev-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maplev-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/maplev-ca/mcp/maplev-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/maplev-ca-mcp.yml
- group: other
  href: https://artifacts.apis.io/maplev-ca/hosts/maplev-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maplev-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/maplev-ca/vendors/maplev-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maplev-ca-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maplev.ca/policies/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maplev.ca/policies/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://maplev.ca/news/
- group: docs
  title: ''
  type: Documentation
  url: https://maplev.ca/guides/
- group: auth
  href: https://artifacts.apis.io/maplev-ca/security/maplev-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maplev-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maplev.ca/
- group: company
  title: ''
  type: About
  url: https://maplev.ca/about/
- group: operate
  title: ''
  type: Contact
  url: https://maplev.ca/contact/
- group: other
  title: ''
  type: ShippingPolicy
  url: https://maplev.ca/policies/shipping/
coverage:
  checked: '2026-11-17'
  detail: Provider documentation consists of HTML guides with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://maplev.ca/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: MapleV is an independent Canadian supplier of aftermarket collision body parts for Tesla Model 3 and Model Y. Founded in 2026 in Vancouver, it serves body shops and Tesla owners across Canada with locally stocked inventory, fast ground courier delivery, formal invoicing using original OE numbers, and a free fit‑return guarantee. The company emphasizes third‑party QIMA inspection, transparent pricing, and a commitment to making collision repair faster and more predictable for Canadian repair shops.
image: https://maplev.ca/og/maplev-brand-1200x630.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at maplev.ca.
  name: MapleV MCP Server
  slug: maplev-ca-mcp-yml
modified: '2026-11-17'
name: MapleV
nav: Providers
network: true
overview: 'MapleV is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Parts, Canada, and Tesla.


  MapleV''s developer surface includes documentation and 13 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.86
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 15.6
    discoverability: 60.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/maplev-ca/maplev-ca-2026-12-08T230031.png
security:
- kind: domain-security
  name: MapleV Domain Security
  slug: maplev-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maplev-ca
tags:
- Company
- Automotive
- Parts
- Canada
- Tesla
website: https://maplev.ca/
---
