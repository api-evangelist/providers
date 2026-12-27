---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    mcp_server: verified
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
  score: 29.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets MCP clients such as Claude, ChatGPT, Codex, Cursor, VS Code and Windsurf run ClothingAI virtual try-ons on the user's account - listing
  name: ClothingAI MCP Server
  slug: clothingai-mcp-server
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/clothingai-app/authentication/clothingai-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clothingai-app-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/clothingai-app/plans/clothingai-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clothingai-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/clothingai-app/llms/clothingai-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clothingai-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/clothingai-app/mcp/clothingai-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clothingai-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clothingai-app/well-known/clothingai-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clothingai-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/clothingai-app/hosts/clothingai-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clothingai-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/clothingai-app/vendors/clothingai-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/clothingai-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clothingai.app/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://clothingai.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clothingai.app/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://clothingai.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://clothingai.app/pricing
- group: auth
  href: https://artifacts.apis.io/clothingai-app/security/clothingai-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clothingai-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clothingai.app
- group: docs
  title: ''
  type: Documentation
  url: https://clothingai.app/mcp-server
created: '2026-12-13'
description: ClothingAI provides an AI‑powered virtual try‑on platform that lets users describe an outfit or upload garments and see them on their own photos while preserving face, body and pose. The service offers a remote MCP server for integration, secured with OAuth 2.1 and API keys, and includes a setup guide. It targets developers building fashion‑related applications.
image: https://clothingai.app/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at clothingai.app over streamable HTTP requiring OAuth; 5 tools listed.
  name: ClothingAI MCP server
  slug: clothingai-mcp-server
modified: '2026-12-21'
name: ClothingAI
nav: Providers
network: true
overview: 'ClothingAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI clothes changer, Virtual Try-On, Image Editing, Fashion, and MCP.


  ClothingAI''s developer surface includes authentication, support, engineering blog, pricing, documentation, and 10 more developer resources.'
plans:
- name: ClothingAI Plans Pricing
  plan_count: 9
  slug: clothingai-app-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 23.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.7
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ClothingAI Authentication
  slug: clothingai-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ClothingAI Domain Security
  slug: clothingai-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clothingai-app
tags:
- AI clothes changer
- Virtual Try-On
- Image Editing
- Fashion
- MCP
website: https://clothingai.app
---
