---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Inbound lead-ingestion endpoint for Artisan campaigns. When a cold outbound, warm outbound or cross-sell/upsell campaign uses Webhook as its data source, Artisan generates a campaign-specific endpoint
  name: Artisan Campaign Webhook API
  slug: campaign-webhook-api
- description: Read-only remote Model Context Protocol server (Streamable HTTP, protocol revision 2025-06-18) exposing Artisan public marketing pages and blog as tools for AI agents, including listing and fetching p
  name: Artisan Content MCP
  slug: content-mcp
artifact_total: 8
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.artisan.co/sign-in?callbackUrl=%2F
- group: operate
  href: https://artifacts.apis.io/artisan/rate-limits/artisan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/artisan-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/artisan/plans/artisan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/artisan-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/artisan/conventions/artisan-conventions.yml
  title: ''
  type: Conventions
  url: conventions/artisan-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.artisan.co/
- group: auth
  href: https://artifacts.apis.io/artisan/security/artisan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/artisan-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/artisan/authentication/artisan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/artisan-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://artisan.statuspage.datadoghq.com
- group: design
  href: https://artifacts.apis.io/artisan/lifecycle/artisan-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/artisan-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/artisan/errors/artisan-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/artisan-error-codes.yml
- group: design
  href: https://artifacts.apis.io/artisan/conformance/artisan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/artisan-conformance.yml
- group: agent
  href: https://artifacts.apis.io/artisan/llms/artisan-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/artisan-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/artisan/llms/artisan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/artisan-llms.txt
- group: other
  href: https://artifacts.apis.io/artisan/a2a/artisan-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/artisan-a2a.yml
- group: agent
  href: https://artifacts.apis.io/artisan/mcp/artisan-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/artisan-mcp.yml
- group: agent
  href: https://artifacts.apis.io/artisan/well-known/artisan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/artisan-well-known.yml
- group: other
  href: https://artifacts.apis.io/artisan/hosts/artisan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artisan-hosts.yml
- group: build
  href: https://artifacts.apis.io/artisan/integrations/artisan-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/artisan-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/artisan/vendors/artisan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/artisan-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.artisan.co/
- group: auth
  href: https://artifacts.apis.io/artisan/security/artisan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artisan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.artisan.co/
- group: docs
  title: ''
  type: Documentation
  url: https://support.artisan.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.artisan.co/quickstart
- group: operate
  title: ''
  type: Support
  url: https://help.artisan.co/
- group: company
  title: ''
  type: Blog
  url: https://www.artisan.co/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.artisan.co/newsroom
- group: commercial
  title: ''
  type: Pricing
  url: https://www.artisan.co/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.artisan.co/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.artisan.co/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.artisan.co/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.artisan.co/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Artisan-AI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/artisanai
- group: other
  title: ''
  type: X
  url: https://x.com/GetArtisanAI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@GetArtisanAI
created: '2026-12-09'
description: Artisan provides AI‑driven sales assistants that automate outbound prospecting (Ava) and inbound lead qualification (Aaron) for B2B companies. The platform finds target accounts, enriches contact data, runs multi‑channel campaigns, books meetings and routes qualified prospects to human reps. It is offered to startups, SMBs and enterprises seeking to scale their sales pipeline with AI employees.
image: https://www.artisan.co/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at www.artisan.co over streamable HTTP; 4 tools listed.
  name: Artisan Content MCP
  slug: artisan-content
modified: '2026-12-09'
name: Artisan
nav: Providers
network: true
overview: 'Artisan is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Outbound Sales, Inbound Sales, B2B Lead Generation, CRM Integration, and Artificial Intelligence.


  Artisan''s developer surface includes authentication, documentation, getting-started guide, support, engineering blog, pricing, YouTube channel, and 29 more developer resources.'
plans:
- name: Artisan Plans Pricing
  plan_count: 3
  slug: artisan-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Artisan Rate Limits
  slug: artisan-rate-limits
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 37.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.07
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 76.7
    operational_transparency: 38.1
  previous_composite: 39.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Artisan Authentication
  slug: artisan-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Artisan Domain Security
  slug: artisan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Artisan Trust Center
  slug: artisan-trust-center
  summary_line: SOC 2 Type II
slug: artisan
tags:
- Outbound Sales
- Inbound Sales
- B2B Lead Generation
- CRM Integration
- Artificial Intelligence
- AI Agents
- Sales Automation
- Webhook
- MCP
website: https://www.artisan.co/
---
