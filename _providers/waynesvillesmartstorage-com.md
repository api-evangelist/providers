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
    consent_identity: signal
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Self‑storage service API (no public machine‑readable contract found).
  name: Waynesville Smart Storage API
  slug: waynesville-smart-storage-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/waynesvillesmartstorage-com/mcp/waynesvillesmartstorage-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/waynesvillesmartstorage-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/waynesvillesmartstorage-com/hosts/waynesvillesmartstorage-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/waynesvillesmartstorage-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/waynesvillesmartstorage-com/vendors/waynesvillesmartstorage-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/waynesvillesmartstorage-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/waynesvillesmartstorage-com/security/waynesvillesmartstorage-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waynesvillesmartstorage-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://waynesvillesmartstorage.com/
- group: docs
  title: ''
  type: Documentation
  url: https://waynesvillesmartstorage.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://waynesvillesmartstorage.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://waynesvillesmartstorage.com/privacy
coverage:
  checked: '2026-11-28'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or MCP contract is available despite a FAQ page.
  evidence:
  - status: 200
    url: https://waynesvillesmartstorage.com/faq
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Waynesville Smart Storage provides self‑storage units in Waynesville, NC, offering climate‑controlled and drive‑up options. Customers can browse unit availability, reserve and sign leases online, and receive a 24/7 gate PIN for secure access. The service emphasizes digital convenience, month‑to‑month rentals, and flexible payment options, including ACH autopay discounts. It serves residential and commercial clients needing secure, climate‑controlled storage for furniture, documents, tools, and more.
image: https://waynesvillesmartstorage.com/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at waynesvillesmartstorage.com.
  name: Waynesville Smart Storage MCP Server
  slug: waynesvillesmartstorage-com-mcp-yml
modified: '2026-11-28'
name: Waynesville Smart Storage
nav: Providers
network: true
overview: 'Waynesville Smart Storage is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Self Storage, Storage, Waynesville, North Carolina, and Cloud-Enabled.


  Waynesville Smart Storage''s developer surface includes documentation and 7 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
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
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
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
  name: Waynesville Smart Storage Domain Security
  slug: waynesvillesmartstorage-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: waynesvillesmartstorage-com
tags:
- Self Storage
- Storage
- Waynesville
- North Carolina
- Cloud-Enabled
website: https://waynesvillesmartstorage.com/
---
