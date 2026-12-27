---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP) that lets an AI assistant work on a user''s AIFlyer.org account: list models and credit prices, quote a job, create one flyer draft set (three hea'
  name: AIFlyer.org MCP Server
  slug: aiflyer-org-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/aiflyer-org/plans/aiflyer-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiflyer-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aiflyer-org/conventions/aiflyer-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aiflyer-org-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aiflyer-org/authentication/aiflyer-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aiflyer-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aiflyer-org/scopes/aiflyer-org-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aiflyer-org-scopes.yml
- group: agent
  href: https://artifacts.apis.io/aiflyer-org/llms/aiflyer-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiflyer-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiflyer-org/mcp/aiflyer-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aiflyer-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aiflyer-org/well-known/aiflyer-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiflyer-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiflyer-org/hosts/aiflyer-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aiflyer-org-hosts.yml
- group: build
  href: https://artifacts.apis.io/aiflyer-org/integrations/aiflyer-org-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aiflyer-org-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aiflyer-org/vendors/aiflyer-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aiflyer-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aiflyer-org/security/aiflyer-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiflyer-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiflyer.org
- group: docs
  title: ''
  type: Documentation
  url: https://aiflyer.org/mcp-server
- group: company
  title: ''
  type: Blog
  url: https://aiflyer.org/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://aiflyer.org/pricing
- group: start
  title: ''
  type: SignUp
  url: https://aiflyer.org/sign-up
- group: operate
  title: ''
  type: Support
  url: https://aiflyer.org/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiflyer.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiflyer.org/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aiflyer.org/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://aiflyer.org/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://aiflyer.org/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://aiflyer.org/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aiflyer.org/mcp
  - status: 200
    url: https://aiflyer.org
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'AIFlyer.org is an AI flyer studio for posters, notices and handouts that get printed and pinned up: events, yard sales, open houses, lost pets, classes and menus. Users type the facts or paste a note; Gemini 3 Flash sorts it into fields and image models (Nano Banana 2.1 or GPT Image 2) draw text-free artwork while every word stays an editable text layer, with tear-off tabs, QR codes, a print check and print-ready PDF exports. It runs a remote MCP server at https://aiflyer.org/mcp (Streamable HTTP, OAuth 2.1 with PKCE) that lets AI assistants quote prices, create flyer draft sets and check credit balances on the user''s account, billed in credits through monthly plans or one-time packs.'
image: https://aiflyer.org/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at aiflyer.org over streamable HTTP requiring OAuth; 7 tools listed.
  name: AIFlyer.org MCP Server
  slug: org-aiflyer-mcp
modified: '2026-12-24'
name: AIFlyer.org
nav: Providers
network: true
overview: 'AIFlyer.org is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Flyers, Design, Generative AI, and Printing.


  AIFlyer.org''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, support, and 17 more developer resources.'
plans:
- name: AIFlyer.org Plans Pricing
  plan_count: 9
  slug: aiflyer-org-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: AIFlyer.org Rate Limits
  slug: aiflyer-org-rate-limits
scopes:
- name: AIFlyer.org Scopes
  scope_count: 4
  slug: aiflyer-org-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 17.9
      score: 36.6
      weight: 0.15
    base: 25.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.23
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 36.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AIFlyer.org Authentication
  slug: aiflyer-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AIFlyer.org Domain Security
  slug: aiflyer-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aiflyer-org
tags:
- Company
- Flyers
- Design
- Generative AI
- Printing
- MCP
- Image Generation
- Marketing
website: https://aiflyer.org
---
