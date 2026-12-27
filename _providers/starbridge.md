---
access_model:
  confidence: high
  label: Book a demo / contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans/starbridge-plans-pricing.yml
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://dashboard.starbridge.ai
  baseurl_source: declared
  description: The Bridges API from Starbridge — 4 operation(s) for bridges.
  name: Starbridge Bridges API
  phrasing_intents:
  - id: listBridges
    intent: List the organization's saved bridges
    question: Which saved bridges watch for buyer activity in my organization?
  - id: getBridge
    intent: Get a saved bridge's configuration
    question: What filter type and status does a particular bridge have?
  - id: listBridgeRows
    intent: List the rows a bridge has produced
    question: What matches has a bridge produced, and which ones are still new?
  - id: setBridgeRowStatus
    intent: Set a bridge row's status
    question: How do I mark a bridge row as actioned or saved?
  phrasing_ops: 4
  slug: starbridge-bridges-api
- baseURL: https://dashboard.starbridge.ai
  baseurl_source: declared
  description: The Buyer API from Starbridge — 4 operation(s) for buyer.
  name: Starbridge Buyer API
  phrasing_intents:
  - id: searchBuyers
    intent: Find a public-sector buyer by name
    question: How do I find a city or school district buyer by name?
  - id: getBuyerAttribute
    intent: Get one attribute of a buyer
    question: What is a buyer's phone number or website?
  - id: getBuyerSummary
    intent: Get a strategy summary for a buyer
    question: What is the buyer doing recently and what are its risks?
  phrasing_ops: 3
  slug: starbridge-buyer-api
- baseURL: https://dashboard.starbridge.ai
  baseurl_source: declared
  description: The Columns API from Starbridge — 1 operation(s) for columns.
  name: Starbridge Columns API
  phrasing_intents:
  - id: getBridgeColumnMetadata
    intent: List a bridge's column settings
    question: Which columns exist on my bridge and how are they configured?
  phrasing_ops: 1
  slug: starbridge-columns-api
- baseURL: https://dashboard.starbridge.ai
  baseurl_source: declared
  description: The External MCP API from Starbridge — 11 operation(s) for external mcp.
  name: Starbridge External MCP API
  phrasing_intents:
  - id: getBuyerAttributesBulk
    intent: Get several attributes of a public-sector buyer
    question: Can I fetch a city's phone number and website in one call?
  phrasing_ops: 1
  slug: starbridge-external-mcp-api
- baseURL: https://dashboard.starbridge.ai
  baseurl_source: declared
  description: The Signal API from Starbridge — 2 operation(s) for signal.
  name: Starbridge Signal API
  phrasing_intents:
  - id: listRecentBuyerSignals
    intent: List recent signals for one buyer
    question: What signals has a particular buyer triggered recently?
  - id: listTopRecentSignals
    intent: List top recent signals across the org
    question: Which signals across the whole organization are the hottest right now?
  phrasing_ops: 2
  slug: starbridge-signal-api
artifact_total: 31
asyncapis:
- description: ''
  name: Starbridge Webhooks
  slug: starbridge-webhooks
collections:
- collection_type: open
  name: Starbridge External Public Bridges API
  slug: open-starbridge-bridges-api
- collection_type: open
  name: Starbridge External Public Bridges Buyer API
  slug: open-starbridge-buyer-api
- collection_type: open
  name: Starbridge External Public Bridges Columns API
  slug: open-starbridge-columns-api
- collection_type: open
  name: Starbridge External Public Bridges External API API
  slug: open-starbridge-external-api-api
- collection_type: open
  name: Starbridge External Public Bridges External MCP API
  slug: open-starbridge-external-mcp-api
- collection_type: open
  name: Starbridge External Public Bridges Signal API
  slug: open-starbridge-signal-api
common:
- group: docs
  href: https://artifacts.apis.io/starbridge/openapi/_original/starbridge-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/starbridge-openapi.json
- group: agent
  href: https://artifacts.apis.io/starbridge/mcp/starbridge-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/starbridge-mcp.yml
- group: build
  href: https://artifacts.apis.io/starbridge/mcp/starbridge-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/starbridge-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/starbridge/a2a/starbridge-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/starbridge-a2a.yml
- group: agent
  href: https://artifacts.apis.io/starbridge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/starbridge/packages/starbridge-packages.yml
  title: ''
  type: Packages
  url: packages/starbridge-packages.yml
- group: auth
  href: https://artifacts.apis.io/starbridge/scopes/starbridge-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/starbridge-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/starbridge/plans/starbridge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/starbridge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/starbridge/rate-limits/starbridge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/starbridge-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/starbridge/security/starbridge-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/starbridge-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/starbridge/security/starbridge-trust-center.yml
  title: ''
  type: Compliance
  url: security/starbridge-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/starbridge/llms/starbridge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/starbridge-llms.txt
- group: design
  href: https://artifacts.apis.io/starbridge/asyncapi/starbridge-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/starbridge-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/starbridge/authentication/starbridge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/starbridge-authentication.yml
- group: design
  href: https://artifacts.apis.io/starbridge/conventions/starbridge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/starbridge-conventions.yml
- group: design
  href: https://artifacts.apis.io/starbridge/conventions/starbridge-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/starbridge-conventions.yml
- group: operate
  href: https://artifacts.apis.io/starbridge/changelog/starbridge-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/starbridge-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://hc.starbridge.ai/release-notes
- group: operate
  title: ''
  type: StatusPage
  url: https://starbridge.statuspage.io
- group: design
  href: https://artifacts.apis.io/starbridge/lifecycle/starbridge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/starbridge-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/starbridge/lifecycle/starbridge-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/starbridge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/starbridge/errors/starbridge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/starbridge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/starbridge/data-model/starbridge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/starbridge-data-model.yml
- group: design
  href: https://artifacts.apis.io/starbridge/conformance/starbridge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/starbridge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/starbridge/well-known/starbridge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/starbridge-well-known.yml
- group: auth
  href: https://artifacts.apis.io/starbridge/security/starbridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starbridge-domain-security.yml
- group: other
  href: https://artifacts.apis.io/starbridge/overlays/starbridge-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/starbridge-openapi-overlay.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://hc.starbridge.ai
- group: docs
  title: ''
  type: APIReference
  url: https://hc.starbridge.ai/api-reference/rest/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://hc.starbridge.ai/api-reference/rest/generating-an-api-key
- group: operate
  title: ''
  type: HelpCenter
  url: https://hc.starbridge.ai
- group: company
  title: ''
  type: Blog
  url: https://starbridge.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/starbridge-ai
- group: start
  title: ''
  type: SignUp
  url: https://auth.starbridge.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://starbridge.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://starbridge.ai/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://starbridge.ai
- group: operate
  title: ''
  type: Support
  url: mailto:support@starbridge.ai
- group: commercial
  href: https://artifacts.apis.io/starbridge/terms/starbridge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/starbridge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/starbridge/privacy/starbridge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/starbridge-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/starbridge/eligibility/starbridge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/starbridge-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/starbridge/ai-preferences/starbridge-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/starbridge-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/starbridge/data-license/starbridge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/starbridge-data-license.yml
created: '2026-07-17'
description: Starbridge is an AI-powered go-to-market and sales-intelligence platform for vendors selling to the public sector and education — government agencies, K-12 school districts, and higher-education institutions. It surfaces early buying signals (RFPs, board meetings, purchases, conferences, contact and job changes), scores and enriches target accounts, and drafts personalized outbound and RFP responses. Starbridge exposes an external REST API (Bearer API keys), Ed25519-signed webhooks, and a hosted OAuth MCP server, plus published Agent Skills, so buyer intelligence can be pulled into CRMs (Salesforce, HubSpot), Slack, Zapier, and AI agents. Backed by Craft Ventures.
finops:
- has_sources: true
  method: derived
  name: Starbridge Finops
  primary_unit: ''
  service_category: ''
  slug: starbridge-finops
  template: true
image: https://cdn.prod.website-files.com/68a834f29776727eae1bc0f6/694fa319b9cd6a197c7be433_1_Starbridge%20Homepage%20OpenGraph.webp
layout: provider
mcp_servers:
- description: Official hosted, remote Model Context Protocol server that brings a Starbridge organization's bridges, feed, signals, and buyer research into any MCP client. Installs as a Claude plugin or as a custom
  name: Starbridge MCP
  slug: starbridge-mcp
modified: '2026-08-14'
name: Starbridge
nav: Providers
network: true
overview: 'Starbridge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Bridges API, Buyer API, Columns API, and 2 more. Tagged areas include Company, Artificial Intelligence, Sales Intelligence, Go-To-Market, and Public Sector.


  The Starbridge catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Starbridge''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, engineering blog, signup flow, and 36 more developer resources.'
plans:
- name: Starbridge Plans Pricing
  plan_count: 0
  slug: starbridge-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Starbridge Rate Limits
  slug: starbridge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Starbridge API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 3
  slug: starbridge-rules
scopes:
- name: Starbridge Scopes
  scope_count: 1
  slug: starbridge-scopes
  summary_line: 1 scope · authorization_code/device_code
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.71
      facet: regulatory
      mean: 13.3
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.73
  coverage:
    artifact_dirs: 39
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 65.5
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 56.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/starbridge/starbridge-2026-08-17T082105.png
security:
- kind: authentication
  name: Starbridge Authentication
  slug: starbridge-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Starbridge Domain Security
  slug: starbridge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Starbridge Trust Center
  slug: starbridge-trust-center
  summary_line: SOC 2 Type II
skill_count: 10
skills:
- name: bridges
  slug: starbridge-bridges
  url: https://artifacts.apis.io/starbridge/skills/starbridge-bridges.md
- name: bulk-request-scoping
  slug: starbridge-bulk-request-scoping
  url: https://artifacts.apis.io/starbridge/skills/starbridge-bulk-request-scoping.md
- name: buyer-attributes
  slug: starbridge-buyer-attributes
  url: https://artifacts.apis.io/starbridge/skills/starbridge-buyer-attributes.md
- name: buyer-identification
  slug: starbridge-buyer-identification
  url: https://artifacts.apis.io/starbridge/skills/starbridge-buyer-identification.md
- name: buyer-signals
  slug: starbridge-buyer-signals
  url: https://artifacts.apis.io/starbridge/skills/starbridge-buyer-signals.md
- name: buyer-summary
  slug: starbridge-buyer-summary
  url: https://artifacts.apis.io/starbridge/skills/starbridge-buyer-summary.md
- name: contact-search
  slug: starbridge-contact-search
  url: https://artifacts.apis.io/starbridge/skills/starbridge-contact-search.md
- name: document-research
  slug: starbridge-document-research
  url: https://artifacts.apis.io/starbridge/skills/starbridge-document-research.md
- name: general-outbound-email
  slug: starbridge-general-outbound-email
  url: https://artifacts.apis.io/starbridge/skills/starbridge-general-outbound-email.md
- name: Starbridge
  slug: starbridge-published-skill
  url: https://artifacts.apis.io/starbridge/skills/starbridge-published-skill.md
slug: starbridge
tags:
- Company
- Artificial Intelligence
- Sales Intelligence
- Go-To-Market
- Public Sector
- Education
- Government
- Procurement
- Buyer Intelligence
- MCP
- A2A
website: https://starbridge.ai
---
