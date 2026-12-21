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
  href: https://artifacts.apis.io/imgtopixel-com/plans/imgtopixel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imgtopixel-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/imgtopixel-com/llms/imgtopixel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imgtopixel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/imgtopixel-com/mcp/imgtopixel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/imgtopixel-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/imgtopixel-com/well-known/imgtopixel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imgtopixel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/imgtopixel-com/hosts/imgtopixel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imgtopixel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/imgtopixel-com/vendors/imgtopixel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imgtopixel-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imgtopixel.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://imgtopixel.com/support
- group: start
  title: ''
  type: SignUp
  url: https://imgtopixel.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imgtopixel.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://imgtopixel.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://imgtopixel.com/pricing
- group: auth
  href: https://artifacts.apis.io/imgtopixel-com/security/imgtopixel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imgtopixel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imgtopixel.com
- group: docs
  title: ''
  type: Documentation
  url: https://imgtopixel.com/mcp-server
coverage:
  checked: '2026-12-13'
  detail: The provider’s documentation is HTML only and no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts are published.
  evidence:
  - status: 200
    url: https://imgtopixel.com/mcp-server
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Img to Pixel provides a remote MCP server that lets AI assistants such as Claude, ChatGPT, Cursor, or VS Code turn user‑uploaded photos into pixel art and generate game‑ready sprite sheets. The service operates via a streamable HTTP endpoint (https://imgtopixel.com/mcp) and requires API keys from the Settings page. Pricing is credit‑based and free tier is available.
image: https://imgtopixel.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at imgtopixel.com.
  name: Img to Pixel MCP Server
  slug: imgtopixel-com-mcp-yml
modified: '2026-12-13'
name: Img to Pixel
nav: Providers
network: true
overview: 'Img to Pixel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Img to Pixel''s developer surface includes support, signup flow, engineering blog, pricing, documentation, and 10 more developer resources.'
plans:
- name: Img to Pixel Plans Pricing
  plan_count: 3
  slug: imgtopixel-com-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 20.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Img to Pixel Domain Security
  slug: imgtopixel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imgtopixel-com
tags:
- Company
website: https://imgtopixel.com
---
