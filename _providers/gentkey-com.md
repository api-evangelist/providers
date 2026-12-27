---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- description: MCP gateway providing a single OAuth‑protected endpoint for multiple connectors. Agents access services like Claude, Cursor, and SaaS platforms via this API.
  name: Gentkey MCP
  slug: gentkey-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/gentkey-com/plans/gentkey-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gentkey-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gentkey-com/llms/gentkey-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gentkey-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gentkey-com/mcp/gentkey-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gentkey-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gentkey-com/well-known/gentkey-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gentkey-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gentkey-com/hosts/gentkey-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gentkey-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gentkey-com/vendors/gentkey-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gentkey-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://gentkey.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gentkey.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gentkey.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.gentkey.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://gentkey.com/blog
- group: auth
  href: https://artifacts.apis.io/gentkey-com/security/gentkey-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gentkey-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gentkey.com/
coverage:
  checked: '2026-11-09'
  detail: MCP endpoint requires OAuth authentication, blocking public access to the API spec.
  evidence:
  - status: 200
    url: https://app.gentkey.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-09'
description: Gentkey provides an MCP gateway that consolidates multiple connector APIs into a single OAuth‑protected endpoint. Agents can access services such as Claude, Cursor, and various SaaS platforms through one URL, with scoped write permissions, enforced constraints, and a full audit trail. The platform emphasizes security, auditability, and ease of integration for AI agents and developers.
image: https://gentkey.com/opengraph-image?ff06fdd37fd75563
layout: provider
mcp_servers:
- description: Remote MCP server at app.gentkey.com requiring OAuth.
  name: Gentkey MCP Server
  slug: gentkey-com-mcp-yml
modified: '2026-11-09'
name: Gentkey
nav: Providers
network: true
overview: 'Gentkey is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Integration, Security, MCP, and Automation.


  Gentkey''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Gentkey Plans Pricing
  plan_count: 2
  slug: gentkey-com-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 18.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gentkey-com/gentkey-com-2026-12-08T211730.png
security:
- kind: domain-security
  name: Gentkey Domain Security
  slug: gentkey-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gentkey-com
tags:
- Artificial Intelligence
- Integration
- Security
- MCP
- Automation
website: https://gentkey.com/
---
