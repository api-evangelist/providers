---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    pagination_ratio: paginated
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Endgame Agentic Access
  operation_count: 17
  slug: end-game-agentic-access
  summary_line: 17 operations · 10 acting
api_count: 2
apis:
- baseURL: https://app.endgame.io
  baseurl_source: declared
  description: The public Threads API from Endgame — 5 operations (create, get, list, rename, delete) rooted at /api/v1 on https://app.endgame.io, authenticated with a Bearer eak_ API key or a WorkOS M2M access toke
  name: Endgame Threads API
  slug: end-game-threads-api
- baseURL: https://app.endgame.io
  baseurl_source: declared
  description: The Internal API from Endgame — 3 operation(s) for internal.
  name: Endgame Internal API
  slug: end-game-internal-api
- baseURL: https://app.endgame.io
  baseurl_source: declared
  description: The Protected Static API from Endgame — 2 operation(s) for protected static.
  name: Endgame Protected Static API
  slug: end-game-protected-static-api
artifact_total: 18
collections:
- collection_type: open
  name: Endgame Public Threads API
  slug: open-end-game-threads-api
common:
- group: commercial
  title: ''
  type: License
  url: https://github.com/Endgame-Labs/endgame-cli/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/end-game/security/end-game-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/end-game-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/end-game/security/end-game-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/end-game-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/end-game/agentic-access/end-game-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/end-game-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/end-game/authentication/end-game-authentication.yml
  title: ''
  type: Authentication
  url: authentication/end-game-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.endgame.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.endgame.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.endgame.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.endgame.io/api-reference/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.endgame.io/api-reference/introduction
- group: auth
  title: ''
  type: Authentication
  url: https://docs.endgame.io/api-reference/authentication
- group: agent
  href: https://artifacts.apis.io/end-game/mcp/end-game-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/end-game-mcp.yml
- group: docs
  href: https://artifacts.apis.io/end-game/openapi/_original/end-game-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/end-game-openapi.json
- group: agent
  href: https://artifacts.apis.io/end-game/llms/end-game-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/end-game-llms.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.endgame.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.endgame.io
- group: operate
  title: ''
  type: Support
  url: https://docs.endgame.io/contact
- group: company
  title: ''
  type: Blog
  url: https://www.endgame.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.endgame.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.endgame.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.endgame.io/trust/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://docs.endgame.io/trust/security
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://docs.endgame.io/vdp
- group: auth
  title: ''
  type: Security
  url: https://docs.endgame.io/vdp
- group: design
  href: https://artifacts.apis.io/end-game/errors/end-game-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/end-game-error-codes.yml
- group: design
  href: https://artifacts.apis.io/end-game/conventions/end-game-conventions.yml
  title: ''
  type: Conventions
  url: conventions/end-game-conventions.yml
- group: design
  href: https://artifacts.apis.io/end-game/data-model/end-game-data-model.yml
  title: ''
  type: DataModel
  url: data-model/end-game-data-model.yml
- group: operate
  href: https://artifacts.apis.io/end-game/rate-limits/end-game-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/end-game-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/end-game/conformance/end-game-conformance.yml
  title: ''
  type: Conformance
  url: conformance/end-game-conformance.yml
- group: design
  href: https://artifacts.apis.io/end-game/lifecycle/end-game-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/end-game-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/end-game/overlays/end-game-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/end-game-openapi-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/end-game/changelog/end-game-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/end-game-changelog.yml
- group: agent
  href: https://artifacts.apis.io/end-game/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/end-game/skills/end-game-published-skill.md
  title: ''
  type: AgentSkill
  url: skills/end-game-published-skill.md
- group: other
  href: https://artifacts.apis.io/end-game/a2a/end-game-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/end-game-a2a.yml
- group: agent
  href: https://artifacts.apis.io/end-game/well-known/end-game-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/end-game-well-known.yml
- group: auth
  href: https://artifacts.apis.io/end-game/scopes/end-game-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/end-game-scopes.yml
- group: build
  href: https://artifacts.apis.io/end-game/packages/end-game-packages.yml
  title: ''
  type: Packages
  url: packages/end-game-packages.yml
- group: build
  href: https://artifacts.apis.io/end-game/cli/end-game-cli.yml
  title: ''
  type: CLI
  url: cli/end-game-cli.yml
- group: build
  href: https://artifacts.apis.io/end-game/mcp/end-game-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/end-game-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/end-game/plans/end-game-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/end-game-plans-pricing.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Endgame-Labs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Endgame-Labs/endgame-cli
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.drata.com/trust/9cbf820f-0c38-11ee-865f-029d78a187d9
- group: agent
  href: https://artifacts.apis.io/end-game/llms/end-game-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/end-game-website-llms.txt
- group: operate
  title: ''
  type: Contact
  url: mailto:support@endgame.io
- group: commercial
  href: https://artifacts.apis.io/end-game/terms/end-game-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/end-game-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/end-game/privacy/end-game-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/end-game-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/end-game/compliance/end-game-compliance.yml
  title: ''
  type: Attestations
  url: compliance/end-game-compliance.yml
- group: other
  href: https://artifacts.apis.io/end-game/eligibility/end-game-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/end-game-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/end-game/ai-preferences/end-game-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/end-game-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/end-game/data-license/end-game-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/end-game-data-license.yml
created: '2026-07-17'
description: Endgame (Endgame Labs, Inc.) is a context graph platform for go-to-market teams and AI agents that turns sales calls, CRM records, emails, Slack conversations, meeting transcripts, and uploaded documents into structured, queryable revenue intelligence. Sales and RevOps users ask questions across their book of business in natural language, and connected AI assistants reach the same knowledge through the Endgame MCP Server. The public REST API (rooted at /api/v1) lets developers create and manage Endgame threads programmatically over HTTPS with Bearer-token authentication, while a broad connector surface ingests context from Salesforce, Gong, Chorus, Clari Copilot, Zoom, Notion, Confluence, Highspot, Seismic, Snowflake, Slack, Microsoft Teams/SharePoint/Outlook, and Google Drive. Endgame was surfaced through the API Evangelist VC-portfolio pipeline and has been enriched from its published developer documentation, OpenAPI, MCP server, and trust/security programs.
finops:
- has_sources: true
  method: derived
  name: Endgame Finops
  primary_unit: ''
  service_category: ''
  slug: end-game-finops
  template: true
image: https://www.endgame.io/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at app.endgame.io over HTTP requiring OAuth; 4 tools listed.
  name: Endgame MCP Server
  slug: endgame
modified: '2026-08-13'
name: Endgame
nav: Providers
network: true
overview: 'Endgame publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Threads API, Internal API, and Protected Static API. Tagged areas include Company, Sales, Revenue Intelligence, Go-To-Market, and Artificial Intelligence.


  The Endgame catalog on APIs.io includes 1 Spectral governance ruleset.


  Endgame''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, support, engineering blog, and 45 more developer resources.'
plans:
- name: Endgame Plans Pricing
  plan_count: 0
  slug: end-game-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Endgame Rate Limits
  slug: end-game-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Endgame API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: end-game-rules
scopes:
- name: Endgame Scopes
  scope_count: 4
  slug: end-game-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.0
      facet: regulatory
      mean: 15.1
      score: 41.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.24
  coverage:
    artifact_dirs: 41
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 53.5
    developer_ergonomics: 71.4
    discoverability: 75.0
    operational_transparency: 61.9
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/end-game/end-game-2026-07-25T213310.png
security:
- kind: authentication
  name: Endgame Authentication
  slug: end-game-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Endgame Domain Security
  slug: end-game-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Endgame Vulnerability Disclosure
  slug: end-game-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Endgame Trust Center
  slug: end-game-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Ask Endgame a revenue question
  slug: end-game-ask-endgame
- name: List, rename, and delete Endgame threads
  slug: end-game-manage-threads
- name: Endgame
  slug: end-game-published-skill
slug: end-game
tags:
- Company
- Sales
- Revenue Intelligence
- Go-To-Market
- Artificial Intelligence
- Agents
- MCP
- Knowledge Graph
- CRM
- Conversation Intelligence
- A2A
website: https://www.endgame.io
---
