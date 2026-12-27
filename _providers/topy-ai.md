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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 294
  human_in_the_loop: 6
  name: TOPY.AI Agentic Access
  operation_count: 514
  slug: topy-ai-agentic-access
  summary_line: 514 operations · 294 acting · 6 human-in-the-loop
api_count: 2
apis:
- description: Remote MCP server (streamable HTTP, OAuth 2.1 with PKCE) exposing the TOPY.AI AI CEO tools to Claude, ChatGPT, Cursor and other MCP clients; changes are previewed first and run only after the user con
  name: TOPY.AI MCP Server
  slug: topy-ai-mcp
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The admin API from TOPY.AI, for admin.
  name: TOPY.AI Admin API
  slug: topy-ai-admin-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The agent API from TOPY.AI, for agent.
  name: TOPY.AI Agent API
  slug: topy-ai-agent-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The auth API from TOPY.AI, for auth.
  name: TOPY.AI Auth API
  slug: topy-ai-auth-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The billing API from TOPY.AI, for billing.
  name: TOPY.AI Billing API
  slug: topy-ai-billing-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The blog API from TOPY.AI, for blog.
  name: TOPY.AI Blog API
  slug: topy-ai-blog-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The business-plan API from TOPY.AI, for business-plan.
  name: TOPY.AI Business Plan API
  slug: topy-ai-business-plan-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The cmo API from TOPY.AI, for cmo.
  name: TOPY.AI Cmo API
  slug: topy-ai-cmo-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The cofounder-context API from TOPY.AI, for cofounder-context.
  name: TOPY.AI Cofounder Context API
  slug: topy-ai-cofounder-context-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The cofounder-team API from TOPY.AI, for cofounder-team.
  name: TOPY.AI Cofounder Team API
  slug: topy-ai-cofounder-team-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The coo API from TOPY.AI, for coo.
  name: TOPY.AI Coo API
  slug: topy-ai-coo-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The cpo API from TOPY.AI, for cpo.
  name: TOPY.AI Cpo API
  slug: topy-ai-cpo-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The cro API from TOPY.AI, for cro.
  name: TOPY.AI Cro API
  slug: topy-ai-cro-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The cso API from TOPY.AI, for cso.
  name: TOPY.AI Cso API
  slug: topy-ai-cso-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The cto API from TOPY.AI, for cto.
  name: TOPY.AI Cto API
  slug: topy-ai-cto-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The domains API from TOPY.AI, for domains.
  name: TOPY.AI Domains API
  slug: topy-ai-domains-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The downloads API from TOPY.AI, for downloads.
  name: TOPY.AI Downloads API
  slug: topy-ai-downloads-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The Founder API from TOPY.AI, for founder.
  name: TOPY.AI Founder API
  slug: topy-ai-founder-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The ideas API from TOPY.AI, for ideas.
  name: TOPY.AI Ideas API
  slug: topy-ai-ideas-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The linkedin-domains API from TOPY.AI, for linkedin-domains.
  name: TOPY.AI Linkedin Domains API
  slug: topy-ai-linkedin-domains-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The Mcp API from TOPY.AI, for mcp.
  name: TOPY.AI MCP API
  slug: topy-ai-mcp-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The Media API from TOPY.AI, for media.
  name: TOPY.AI Media API
  slug: topy-ai-media-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The Oauth API from TOPY.AI, for oauth.
  name: TOPY.AI OAuth API
  slug: topy-ai-oauth-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The onboarding API from TOPY.AI, for onboarding.
  name: TOPY.AI Onboarding API
  slug: topy-ai-onboarding-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The onboarding-chat API from TOPY.AI, for onboarding-chat.
  name: TOPY.AI Onboarding Chat API
  slug: topy-ai-onboarding-chat-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The ops-admin API from TOPY.AI, for ops-admin.
  name: TOPY.AI Ops Admin API
  slug: topy-ai-ops-admin-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The posts API from TOPY.AI, for posts.
  name: TOPY.AI Posts API
  slug: topy-ai-posts-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The producthunt API from TOPY.AI, for producthunt.
  name: TOPY.AI Producthunt API
  slug: topy-ai-producthunt-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The project-cfo API from TOPY.AI, for project-cfo.
  name: TOPY.AI Project Cfo API
  slug: topy-ai-project-cfo-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The project-finance API from TOPY.AI, for project-finance.
  name: TOPY.AI Project Finance API
  slug: topy-ai-project-finance-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The project-fundraising API from TOPY.AI, for project-fundraising.
  name: TOPY.AI Project Fundraising API
  slug: topy-ai-project-fundraising-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The project-operating API from TOPY.AI, for project-operating.
  name: TOPY.AI Project Operating API
  slug: topy-ai-project-operating-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The project-resources API from TOPY.AI, for project-resources.
  name: TOPY.AI Project Resources API
  slug: topy-ai-project-resources-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The project-signals API from TOPY.AI, for project-signals.
  name: TOPY.AI Project Signals API
  slug: topy-ai-project-signals-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The projects API from TOPY.AI, for projects.
  name: TOPY.AI Projects API
  slug: topy-ai-projects-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The public-data-rooms API from TOPY.AI, for public-data-rooms.
  name: TOPY.AI Public Data Rooms API
  slug: topy-ai-public-data-rooms-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The routines API from TOPY.AI, for routines.
  name: TOPY.AI Routines API
  slug: topy-ai-routines-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The service-keys API from TOPY.AI, for service-keys.
  name: TOPY.AI Service Keys API
  slug: topy-ai-service-keys-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The sites API from TOPY.AI, for sites.
  name: TOPY.AI Sites API
  slug: topy-ai-sites-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The system API from TOPY.AI, for system.
  name: TOPY.AI System API
  slug: topy-ai-system-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The Upload API from TOPY.AI, for upload.
  name: TOPY.AI Upload API
  slug: topy-ai-upload-api
- baseURL: https://topy.ai
  baseurl_source: declared
  description: The .well Known API from TOPY.AI, for .well known.
  name: TOPY.AI .well Known API
  slug: topy-ai-well-known-api
artifact_total: 60
common:
- group: agent
  href: https://artifacts.apis.io/topy-ai/agentic-access/topy-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/topy-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/topy-ai/plans/topy-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/topy-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/topy-ai/rules/topy-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/topy-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/topy-ai/json-ld/topy-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/topy-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/topy-ai/vocabulary/topy-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/topy-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/topy-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/topy-ai/data-model/topy-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/topy-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/topy-ai/cli/topy-ai-cli.yml
  title: ''
  type: CLI
  url: cli/topy-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/topy-ai/conventions/topy-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/topy-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/topy-ai/conventions/topy-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/topy-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/topy-ai/scopes/topy-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/topy-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/topy-ai/errors/topy-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/topy-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/topy-ai/conformance/topy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/topy-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/topy-ai/llms/topy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/topy-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/topy-ai/mcp/topy-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/topy-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/topy-ai/mcp/topy-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/topy-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/topy-ai/well-known/topy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/topy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/topy-ai/hosts/topy-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/topy-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/topy-ai/integrations/topy-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/topy-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/topy-ai/vendors/topy-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/topy-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/topy-ai/packages/topy-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/topy-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/topy-ai/packages/topy-ai-packages.yml
  title: ''
  type: Packages
  url: packages/topy-ai-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://topy.ai/topic/support
- group: auth
  href: https://artifacts.apis.io/topy-ai/authentication/topy-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/topy-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/topy-ai/security/topy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://topy.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://topy.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://topy.ai/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://topy.ai/api/docs
- group: company
  title: ''
  type: Blog
  url: https://topy.ai/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://topy.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://topy.ai/auth/register
- group: start
  title: ''
  type: Login
  url: https://topy.ai/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://topy.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://topy.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TOPY-AI-LTD
- group: company
  title: ''
  type: About
  url: https://topy.ai/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://topy.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://topy.ai/privacy
created: '2026-12-24'
description: TOPY.AI is an AI CEO for founders, provided by TOPY AI LTD (a private limited company registered in England). It writes investor-ready business plans, revises them when a figure, milestone or the team changes, drafts SEIS Advance Assurance applications, and keeps the founder's CEO records such as decisions, risks, investors and growth experiments. The same tools are exposed to agents through a remote MCP server with OAuth 2.1, a local stdio MCP package, the ceo-cli command line tool, installable agent skills and a REST API under topy.ai/api/v1.
image: https://topy.ai/og-image.png
json_schemas:
- name: ContactUpsert
  property_count: 13
  slug: topy-ai-contact-upsert
- name: MemoryAdd
  property_count: 9
  slug: topy-ai-memory-add
- name: ReceiptsApply
  property_count: 17
  slug: topy-ai-receipts-apply
- name: ReceiptsConfig
  property_count: 16
  slug: topy-ai-receipts-config
- name: TodoAdd
  property_count: 15
  slug: topy-ai-todo-add
- name: TodoUpdate
  property_count: 16
  slug: topy-ai-todo-update
jsonld:
- class_count: 120
  name: Topy Ai Context
  property_count: 284
  slug: topy-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at topy.ai requiring OAuth; 438 tools listed.
  name: TOPY.AI MCP Server
  slug: topy-ai-mcp-server
modified: '2026-12-24'
name: TOPY.AI
nav: Providers
network: true
overview: 'TOPY.AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Admin API, Agent API, Auth API, and 39 more. Tagged areas include Company, Artificial Intelligence, Business Plans, Startups, and Fundraising.


  The TOPY.AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TOPY.AI''s developer surface includes CLI, support, authentication, documentation, API reference, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: TOPY.AI Plans Pricing
  plan_count: 3
  slug: topy-ai-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: TOPY.AI Rate Limits
  slug: topy-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: TOPY.AI API Rules
  rule_count: 49
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 13
  slug: topy-ai-rules
scopes:
- name: TOPY.AI Scopes
  scope_count: 3
  slug: topy-ai-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.83
      facet: regulatory
      mean: 15.1
      score: 34.0
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 53.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.9
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 41
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: TOPY.AI Authentication
  slug: topy-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: TOPY.AI Domain Security
  slug: topy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: topy-ai-generate-business-plan
  slug: topy-ai-generate-business-plan
  url: https://artifacts.apis.io/topy-ai/skills/topy-ai-generate-business-plan.md
- name: topy-ai-investor-update
  slug: topy-ai-investor-update
  url: https://artifacts.apis.io/topy-ai/skills/topy-ai-investor-update.md
- name: topy-ai-revise-business-plan
  slug: topy-ai-revise-business-plan
  url: https://artifacts.apis.io/topy-ai/skills/topy-ai-revise-business-plan.md
slug: topy-ai
tags:
- Company
- Artificial Intelligence
- Business Plans
- Startups
- Fundraising
- MCP
- Founders
- Financial Forecasting
website: https://topy.ai/
---
