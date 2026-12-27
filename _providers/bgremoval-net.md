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
    mcp_registry_listing: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BGRemoval offers a streamable HTTP MCP API with OAuth protection for background removal operations. Documentation is provided at the MCP server page.
  name: BGRemoval API
  slug: bgremoval-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/bgremoval-net/plans/bgremoval-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bgremoval-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/bgremoval-net/llms/bgremoval-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bgremoval-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/bgremoval-net/mcp/bgremoval-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bgremoval-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bgremoval-net/well-known/bgremoval-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bgremoval-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/bgremoval-net/hosts/bgremoval-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bgremoval-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/bgremoval-net/vendors/bgremoval-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bgremoval-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bgremoval.net/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://bgremoval.net/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bgremoval.net/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bgremoval-net/security/bgremoval-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bgremoval-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bgremoval.net
- group: docs
  title: ''
  type: Documentation
  url: https://bgremoval.net/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://bgremoval.net/pricing
- group: company
  title: ''
  type: Blog
  url: https://bgremoval.net/blog
- group: start
  title: ''
  type: SignUp
  url: https://bgremoval.net/sign-up
coverage:
  checked: '2026-12-07'
  detail: Provider docs are markdown files without a machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://bgremoval.net
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-07'
description: BGRemoval provides an online background removal service that lets users upload photos of people, products, or pets and receive transparent PNG cut-outs instantly. The platform offers a free tier with five standard cut‑outs per day and paid plans with credit packs for higher‑resolution HD removals. It supports multiple image formats, batch uploads, and integrates via a streamable HTTP MCP API with OAuth protection.
image: https://bgremoval.net/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at bgremoval.net requiring OAuth.
  name: BGRemoval MCP Server
  slug: bgremoval-net-mcp-yml
modified: '2026-12-07'
name: BGRemoval
nav: Providers
network: true
overview: 'BGRemoval is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Background Removal, Image Processing, Artificial Intelligence, and Software-as-a-Service.


  BGRemoval''s developer surface includes support, documentation, pricing, engineering blog, signup flow, and 10 more developer resources.'
plans:
- name: BGRemoval Plans Pricing
  plan_count: 6
  slug: bgremoval-net-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 21.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.45
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: BGRemoval Domain Security
  slug: bgremoval-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bgremoval-net
tags:
- Background Removal
- Image Processing
- Artificial Intelligence
- Software-as-a-Service
website: https://bgremoval.net
---
