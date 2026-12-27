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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tobid-tw/mcp/tobid-tw-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tobid-tw-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tobid-tw/well-known/tobid-tw-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tobid-tw-well-known.yml
- group: other
  href: https://artifacts.apis.io/tobid-tw/hosts/tobid-tw-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tobid-tw-hosts.yml
- group: other
  href: https://artifacts.apis.io/tobid-tw/vendors/tobid-tw-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tobid-tw-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tobid-tw/security/tobid-tw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tobid-tw-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tobid.tw/
- group: docs
  title: ''
  type: Documentation
  url: https://tobid.tw/guide
- group: commercial
  title: ''
  type: Pricing
  url: https://tobid.tw/?pricing=1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tobid.tw/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tobid.tw/privacy
- group: operate
  title: ''
  type: Contact
  url: https://tobid.tw/about
created: '2026-11-26'
description: ToBid is a Taiwanese free platform that aggregates and analyzes government procurement announcements from the public e‑procurement system. It provides searchable databases of tenders, award records, vendor statistics, and price analysis, enabling contractors to find opportunities, track competitors, and receive daily alerts. The service is operated by 銀好資訊企業社 and offers both free access with usage limits and paid plans for advanced data export and AI‑assisted query via MCP integration.
image: https://tobid.tw/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.tobid.tw.
  name: ToBid MCP Server
  slug: tobid-tw-mcp-yml
modified: '2026-11-26'
name: ToBid
nav: Providers
network: true
overview: 'ToBid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Procurement, Taiwan, Data, and Free.


  ToBid''s developer surface includes documentation, pricing, and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 13.3
      score: 15.2
      weight: 0.15
    base: 12.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.42
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ToBid Domain Security
  slug: tobid-tw-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tobid-tw
tags:
- Government
- Procurement
- Taiwan
- Data
- Free
website: https://tobid.tw/
---
