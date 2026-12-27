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
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Per-Home remote MCP server (streamable HTTP) exposing Oki''s tools to agents: search across files, photos, mail, messages, people, places and calendar; read and edit Pages; manage, share, version, rewi'
  name: Oki Home MCP Server
  slug: oki-home-mcp
artifact_total: 7
asyncapis:
- description: ''
  name: Oki Webhooks
  slug: oki-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/oki/plans/oki-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oki-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oki/asyncapi/oki-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/oki-webhooks.yml
- group: build
  href: https://artifacts.apis.io/oki/cli/oki-cli.yml
  title: ''
  type: CLI
  url: cli/oki-cli.yml
- group: design
  href: https://artifacts.apis.io/oki/conventions/oki-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oki-conventions.yml
- group: auth
  href: https://artifacts.apis.io/oki/authentication/oki-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oki-authentication.yml
- group: agent
  href: https://artifacts.apis.io/oki/llms/oki-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oki-llms.txt
- group: build
  href: https://artifacts.apis.io/oki/mcp/oki-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/oki-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/oki/hosts/oki-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oki-hosts.yml
- group: build
  href: https://artifacts.apis.io/oki/integrations/oki-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/oki-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oki/vendors/oki-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oki-vendors.yml
- group: auth
  href: https://artifacts.apis.io/oki/security/oki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oki-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://okihome.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://okihome.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://okihome.ai/developers
- group: company
  title: ''
  type: Blog
  url: https://okihome.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://okihome.ai/help
- group: operate
  title: ''
  type: FAQ
  url: https://okihome.ai/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://okihome.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://okihome.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://okihome.ai/security
- group: commercial
  title: ''
  type: Pricing
  url: https://okihome.ai/preorder
- group: company
  title: ''
  type: About
  url: https://okihome.ai/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://okihome.ai/privacy
created: '2026-12-23'
description: Oki Applications Inc. builds Oki Home, a private, always-on "memory computer" that stores a person's or family's files, photos, mail, messages, calendar and notes on hardware they own (or in an isolated Oki Cloud Workspace) and runs local AI to organize and search them. Every Oki Home is its own MCP server, so Claude, ChatGPT, Codex, Cursor and other agents can search, read, save, share and sync the owner's data with OAuth sign-in or a bearer access token; an oki command line and signed file-change webhooks expose the same tools. Backed by Y Combinator (W25) and MiraclePlus.
image: https://okihome.ai/share/home-v2.jpg
layout: provider
mcp_servers:
- description: Every Oki Home is its own MCP server (streamable HTTP) at a per-Home address under okihome.ai. The endpoint is templated by the owner's Home name; there is no shared multi-tenant MCP endpoint.
  name: Oki Home MCP server
  slug: oki-home-mcp-server
modified: '2026-12-23'
name: Oki
nav: Providers
network: true
overview: 'Oki is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal AI, MCP, Personal Data, and File Storage.


  The Oki catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Oki''s developer surface includes CLI, authentication, documentation, engineering blog, support, FAQ, pricing, and 16 more developer resources.'
plans:
- name: Oki Plans Pricing
  plan_count: 5
  slug: oki-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Oki Rate Limits
  slug: oki-rate-limits
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 38.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.85
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 46.5
    discoverability: 68.3
    operational_transparency: 16.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Oki Authentication
  slug: oki-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Oki Domain Security
  slug: oki-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oki
tags:
- Company
- Personal AI
- MCP
- Personal Data
- File Storage
- Local AI
- Hardware
- Privacy
website: https://okihome.ai
---
