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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 2
  name: traxy Agentic Access
  operation_count: 71
  slug: traxy-ai-agentic-access
  summary_line: 71 operations · 20 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.traxy.ai/api/v1
  baseurl_source: declared
  description: The Customer REST API from traxy, for customer rest.
  name: traxy Customer REST API
  slug: traxy-ai-customer-rest-api
- baseURL: https://api.traxy.ai/api/v1
  baseurl_source: declared
  description: The Lead requests API from traxy, for lead requests.
  name: traxy Lead requests API
  slug: traxy-ai-lead-requests-api
- baseURL: https://api.traxy.ai/api/v1
  baseurl_source: declared
  description: The MCP API from traxy, for mcp.
  name: traxy MCP API
  slug: traxy-ai-mcp-api
- baseURL: https://api.traxy.ai/api/v1
  baseurl_source: declared
  description: The MCP OAuth API from traxy, for mcp oauth.
  name: traxy MCP OAuth API
  slug: traxy-ai-mcp-oauth-api
- baseURL: https://api.traxy.ai/api/v1
  baseurl_source: declared
  description: The Ordinal Audience Analytics API from traxy, for ordinal audience analytics.
  name: traxy Ordinal Audience Analytics API
  slug: traxy-ai-ordinal-audience-analytics-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/traxy-ai/agentic-access/traxy-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/traxy-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/traxy-ai/rate-limits/traxy-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/traxy-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/traxy-ai/plans/traxy-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/traxy-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/traxy-ai/rules/traxy-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/traxy-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/traxy-ai/json-ld/traxy-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/traxy-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/traxy-ai/vocabulary/traxy-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/traxy-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/traxy-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/traxy-ai/data-model/traxy-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/traxy-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/traxy-ai/cli/traxy-ai-cli.yml
  title: ''
  type: CLI
  url: cli/traxy-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/traxy-ai/changelog/traxy-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/traxy-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/traxy-ai/conventions/traxy-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/traxy-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/traxy-ai/conventions/traxy-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/traxy-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/traxy-ai/security/traxy-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/traxy-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/traxy-ai/authentication/traxy-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/traxy-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/traxy-ai/lifecycle/traxy-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/traxy-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/traxy-ai/lifecycle/traxy-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/traxy-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/traxy-ai/errors/traxy-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/traxy-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/traxy-ai/errors/traxy-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/traxy-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/traxy-ai/conformance/traxy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/traxy-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/traxy-ai/overlays/traxy-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/traxy-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/traxy-ai/llms/traxy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/traxy-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/traxy-ai/mcp/traxy-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/traxy-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/traxy-ai/well-known/traxy-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/traxy-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/traxy-ai/well-known/traxy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/traxy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/traxy-ai/hosts/traxy-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/traxy-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/traxy-ai/integrations/traxy-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/traxy-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/traxy-ai/vendors/traxy-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/traxy-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/traxy-ai/packages/traxy-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/traxy-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/traxy-ai/packages/traxy-ai-packages.yml
  title: ''
  type: Packages
  url: packages/traxy-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/traxy-ai/scopes/traxy-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/traxy-ai-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://traxy.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.traxy.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.traxy.ai/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.traxy.ai/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.traxy.ai/whats-new
- group: agent
  title: ''
  type: MCPServer
  url: https://docs.traxy.ai/integrations/ai-clients
- group: company
  title: ''
  type: Blog
  url: https://traxy.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://traxy.ai/news
- group: commercial
  title: ''
  type: Pricing
  url: https://traxy.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://traxy.ai/contact
- group: company
  title: ''
  type: About
  url: https://traxy.ai/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/traxy-ai
- group: start
  title: ''
  type: SignUp
  url: https://app.traxy.ai/signup?next=%2Fhome
- group: start
  title: ''
  type: Login
  url: https://app.traxy.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://traxy.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://traxy.ai/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://traxy.ai/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/traxy-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/traxy_ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@traxy-ai
- group: auth
  href: https://artifacts.apis.io/traxy-ai/security/traxy-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/traxy-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/traxy-ai/security/traxy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traxy-ai-domain-security.yml
created: '2026-12-24'
description: traxy (traxy, inc., New York) is a B2B go-to-market platform that finds prospects through their LinkedIn activity (posts, comments, likes, profile views and competitor engagement), checks them against an ideal customer profile, enriches and researches each lead, and drafts LinkedIn and email outreach that sends from the customer's own accounts after approval. It exposes a customer Leads API and a remote OAuth MCP server (Streamable HTTP) so AI clients such as Claude, ChatGPT, Cursor and Codex can request leads, manage lists and prepare campaigns, plus open-source plugin skills on GitHub.
image: https://traxy.ai/icon-512.png
json_schemas:
- name: CustomerMeetingsFeed
  property_count: 2
  slug: traxy-ai-customer-meetings-feed
- name: CustomerMeetingsSummary
  property_count: 6
  slug: traxy-ai-customer-meetings-summary
- name: LeadRequest
  property_count: 19
  slug: traxy-ai-lead-request
- name: Lead
  property_count: 8
  slug: traxy-ai-lead
- name: PostSummary
  property_count: 1
  slug: traxy-ai-post-summary
- name: WorkspaceAccess
  property_count: 3
  slug: traxy-ai-workspace-access
jsonld:
- class_count: 104
  name: Traxy Ai Context
  property_count: 246
  slug: traxy-ai-context
layout: provider
mcp_servers:
- description: ''
  name: traxy MCP Server
  slug: ai-clients
modified: '2026-12-24'
name: traxy
nav: Providers
network: true
overview: 'traxy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Customer REST API, Lead requests API, MCP API, and 2 more. Tagged areas include Company, Sales, Lead Generation, B2B, and LinkedIn.


  The traxy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  traxy''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 45 more developer resources.'
plans:
- name: traxy Plans Pricing
  plan_count: 3
  slug: traxy-ai-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: traxy Rate Limits
  slug: traxy-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: traxy API Rules
  rule_count: 62
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 10
  slug: traxy-ai-rules
scopes:
- name: traxy Scopes
  scope_count: 24
  slug: traxy-ai-scopes
  summary_line: 24 scopes · authorizationCode
score:
  band: exemplar
  composite: 71.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.66
      facet: regulatory
      mean: 15.1
      score: 39.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 64.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.1
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 75.8
    developer_ergonomics: 64.5
    discoverability: 86.7
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: traxy Authentication
  slug: traxy-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: traxy Domain Security
  slug: traxy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: traxy Vulnerability Disclosure
  slug: traxy-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: traxy-manage-lead-lists
  slug: traxy-ai-manage-lead-lists
  url: https://artifacts.apis.io/traxy-ai/skills/traxy-ai-manage-lead-lists.md
- name: traxy-manage-suppression
  slug: traxy-ai-manage-suppression
  url: https://artifacts.apis.io/traxy-ai/skills/traxy-ai-manage-suppression.md
- name: traxy-outreach-inbox
  slug: traxy-ai-outreach-inbox
  url: https://artifacts.apis.io/traxy-ai/skills/traxy-ai-outreach-inbox.md
- name: traxy-performance-report
  slug: traxy-ai-performance-report
  url: https://artifacts.apis.io/traxy-ai/skills/traxy-ai-performance-report.md
- name: traxy-request-leads
  slug: traxy-ai-request-leads
  url: https://artifacts.apis.io/traxy-ai/skills/traxy-ai-request-leads.md
- name: traxy-review-leads
  slug: traxy-ai-review-leads
  url: https://artifacts.apis.io/traxy-ai/skills/traxy-ai-review-leads.md
slug: traxy-ai
tags:
- Company
- Sales
- Lead Generation
- B2B
- LinkedIn
- Outbound
- Prospecting
- MCP
- Artificial Intelligence
website: https://traxy.ai
---
