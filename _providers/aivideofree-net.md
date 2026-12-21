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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aivideofree-net/plans/aivideofree-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aivideofree-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aivideofree-net/llms/aivideofree-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aivideofree-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/aivideofree-net/mcp/aivideofree-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aivideofree-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aivideofree-net/well-known/aivideofree-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aivideofree-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/aivideofree-net/hosts/aivideofree-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aivideofree-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/aivideofree-net/vendors/aivideofree-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aivideofree-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aivideofree.net/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://aivideofree.net/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aivideofree.net/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://aivideofree.net/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://aivideofree.net/pricing
- group: auth
  href: https://artifacts.apis.io/aivideofree-net/security/aivideofree-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aivideofree-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aivideofree.net
- group: docs
  title: ''
  type: Documentation
  url: https://aivideofree.net/mcp-server
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aivideofree.net/mcp
  - status: 200
    url: https://aivideofree.net
  reason: partner-login
  state: gated
created: '2026-12-13'
description: AI Video Free offers a free AI-powered video generation service that creates short video clips from text prompts or photos. Users can generate one 6‑second clip per day without watermarks after a brief wait. The platform provides a web interface, an MCP server for API access, and documentation for developers.
image: https://aivideofree.net/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at aivideofree.net.
  name: AI Video Free MCP Server
  slug: aivideofree-net-mcp-yml
modified: '2026-12-13'
name: AI Video Free
nav: Providers
network: true
overview: 'AI Video Free is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Video, Video Generation, Photo to Video, and Credit.


  AI Video Free''s developer surface includes support, engineering blog, pricing, documentation, and 10 more developer resources.'
plans:
- name: AI Video Free Plans Pricing
  plan_count: 10
  slug: aivideofree-net-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 17.9
      score: 17.1
      weight: 0.15
    base: 18.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AI Video Free Domain Security
  slug: aivideofree-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aivideofree-net
tags:
- AI Video
- Video Generation
- Photo to Video
- Credit
website: https://aivideofree.net
---
