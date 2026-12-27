---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Hosted remote MCP server that lets an AI assistant see a Vibedna account library and plan, read owned journals, search and read Hub skills, fetch download links for Systems and tools, and on paid plan
  name: Vibedna MCP Connector
  slug: vibedna-mcp-connector
- description: 'Open-source (MIT) local stdio MCP server that drives the Gumroad API v2 from chat: create, update, publish and archive products, manage files, images, offer codes, custom fields and webhooks, list and'
  name: GumroadDNA MCP
  slug: gumroad-dna-mcp
- description: Public, unauthenticated JSON endpoint listing Vibedna journals (field manuals from shipped builds) with slug, title, domain, tier, price, description, covered tool stack and a hosted checkout URL, plu
  name: Vibedna Journals Catalog API
  slug: journals-catalog
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/vibedna-ai/rate-limits/vibedna-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vibedna-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vibedna-ai/plans/vibedna-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vibedna-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vibedna-ai/changelog/vibedna-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vibedna-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/vibedna-ai/authentication/vibedna-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vibedna-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/vibedna-ai/llms/vibedna-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibedna-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/vibedna-ai/mcp/vibedna-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vibedna-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vibedna-ai/well-known/vibedna-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vibedna-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vibedna-ai/hosts/vibedna-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vibedna-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/vibedna-ai/integrations/vibedna-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vibedna-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vibedna-ai/vendors/vibedna-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vibedna-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/vibedna-ai/packages/vibedna-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/vibedna-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/vibedna-ai/packages/vibedna-ai-packages.yml
  title: ''
  type: Packages
  url: packages/vibedna-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/vibedna-ai/security/vibedna-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibedna-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibedna.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://vibedna.ai/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://vibedna.ai/connect
- group: company
  title: ''
  type: Blog
  url: https://vibedna.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://vibedna.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://vibedna.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibedna.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibedna.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/marstudio360
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://vibedna.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://vibedna.ai/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://vibedna.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://vibedna.ai/api/mcp
  - status: 200
    url: https://vibedna.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Vibedna (vibedna.ai) makes MCP tools, studios and packaged 'Systems' that run with a customer's own AI assistant. It runs a hosted MCP connector at vibedna.ai/api/mcp, signed in with OAuth, that exposes a user's library, journals, Hub skills and, on paid plans, research tools for marketplaces, books, YouTube and ads. It also publishes open-source local MCP servers, including GumroadDNA, which drives the Gumroad API v2 (products, files, sales, refunds, licenses, offer codes, webhooks) from chat, plus Neural DNA memory, Vault and VibeGen.
image: https://vibedna.ai/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at vibedna.ai over streamable HTTP requiring OAuth; 57 tools listed.
  name: Vibedna
  slug: vibedna
modified: '2026-12-24'
name: Vibedna
nav: Providers
network: true
overview: 'Vibedna is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Gumroad, and Creator Tools.


  Vibedna''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 18 more developer resources.'
plans:
- name: Vibedna Plans Pricing
  plan_count: 4
  slug: vibedna-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Vibedna Rate Limits
  slug: vibedna-ai-rate-limits
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 32.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.77
  coverage:
    artifact_dirs: 13
    catalog_earned: 55.0
    catalog_earned_first_party: 20.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 81.7
    operational_transparency: 38.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vibedna Authentication
  slug: vibedna-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Vibedna Domain Security
  slug: vibedna-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vibedna-ai
tags:
- Company
- MCP
- AI Agents
- Gumroad
- Creator Tools
- Developer Tools
- Open Source
website: https://vibedna.ai/
---
