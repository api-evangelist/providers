---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: AirOps Agentic Access
  operation_count: 42
  slug: airops-agentic-access
  summary_line: 42 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: An endpoint for interacting with Agent apps using chat messages.
  name: AirOps Agent API
  slug: airops-agent-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: The Analytics API from AirOps — 1 operation(s) for analytics.
  name: AirOps Analytics API
  slug: airops-analytics-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: The Answers API from AirOps — 2 operation(s) for answers.
  name: AirOps Answers API
  slug: airops-answers-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: Endpoints for listing and retrieving app information.
  name: AirOps Apps API
  slug: airops-apps-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: Endpoints for managing brand kits and their associated resources.
  name: AirOps Brand Kits API
  slug: airops-brand-kits-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: The Citations API from AirOps — 2 operation(s) for citations.
  name: AirOps Citations API
  slug: airops-citations-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: The Competitors API from AirOps — 2 operation(s) for competitors.
  name: AirOps Competitors API
  slug: airops-competitors-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: The Content Updates API from AirOps — 3 operation(s) for content updates.
  name: AirOps Content Updates API
  slug: airops-content-updates-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: An execution is a single run of an app, it contains the inputs, outputs, and status of the run, and can be used to check the status of the run.
  name: AirOps Executions API
  slug: airops-executions-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: Endpoints for managing workspace files.
  name: AirOps Files API
  slug: airops-files-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: Endpoints for working with grid data and CSV exports.
  name: AirOps Grids API
  slug: airops-grids-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: Endpoints for managing memory stores (vector stores) and document search.
  name: AirOps Memory Stores API
  slug: airops-memory-stores-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: The Personas API from AirOps — 2 operation(s) for personas.
  name: AirOps Personas API
  slug: airops-personas-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: The Prompts API from AirOps — 2 operation(s) for prompts.
  name: AirOps Prompts API
  slug: airops-prompts-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: The Sentiment Theme Answers API from AirOps — 1 operation(s) for sentiment theme answers.
  name: AirOps Sentiment Theme Answers API
  slug: airops-sentiment-theme-answers-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: The Tags API from AirOps — 2 operation(s) for tags.
  name: AirOps Tags API
  slug: airops-tags-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: The Topics API from AirOps — 2 operation(s) for topics.
  name: AirOps Topics API
  slug: airops-topics-api
- baseURL: https://api.airops.com
  baseurl_source: declared
  description: The Web Pages API from AirOps — 1 operation(s) for web pages.
  name: AirOps Web Pages API
  slug: airops-web-pages-api
artifact_total: 38
asyncapis:
- description: ''
  name: Airops Webhooks
  slug: airops-webhooks
collections:
- collection_type: open
  name: API V1
  slug: open-airops-api
common:
- group: other
  href: https://artifacts.apis.io/airops/capabilities/airops-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/airops-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/airops/agentic-access/airops-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airops-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/airops/security/airops-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/airops-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/airops/security/airops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airops-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.airops.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.airops.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.airops.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.airops.com/api-reference/api-reference/executions
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.airops.com/getting-started/readme
- group: auth
  href: https://artifacts.apis.io/airops/authentication/airops-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airops-authentication.yml
- group: agent
  href: https://artifacts.apis.io/airops/mcp/airops-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/airops-mcp.yml
- group: agent
  href: https://artifacts.apis.io/airops/llms/airops-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airops-llms.txt
- group: agent
  href: https://artifacts.apis.io/airops/well-known/airops-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airops-well-known.yml
- group: auth
  href: https://artifacts.apis.io/airops/well-known/airops-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airops-security.txt
- group: auth
  href: https://artifacts.apis.io/airops/scopes/airops-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/airops-scopes.yml
- group: build
  href: https://artifacts.apis.io/airops/packages/airops-packages.yml
  title: ''
  type: SDKs
  url: packages/airops-packages.yml
- group: build
  href: https://artifacts.apis.io/airops/packages/airops-packages.yml
  title: ''
  type: Packages
  url: packages/airops-packages.yml
- group: design
  href: https://artifacts.apis.io/airops/conventions/airops-conventions.yml
  title: ''
  type: Conventions
  url: conventions/airops-conventions.yml
- group: design
  href: https://artifacts.apis.io/airops/errors/airops-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/airops-error-codes.yml
- group: design
  href: https://artifacts.apis.io/airops/asyncapi/airops-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/airops-webhooks.yml
- group: design
  href: https://artifacts.apis.io/airops/lifecycle/airops-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/airops-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.airops.com/
- group: design
  href: https://artifacts.apis.io/airops/conformance/airops-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airops-conformance.yml
- group: docs
  href: https://artifacts.apis.io/airops/openapi/_original/airops-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/airops-api-openapi.yml
- group: other
  href: https://artifacts.apis.io/airops/overlays/airops-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airops-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/airops/data-model/airops-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airops-data-model.yml
- group: build
  href: https://artifacts.apis.io/airops/mcp/airops-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/airops-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/airops/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/airops/plans/airops-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airops-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/airops/rate-limits/airops-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airops-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/airops/changelog/airops-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/airops-changelog.yml
- group: start
  href: https://artifacts.apis.io/airops/sandbox/airops-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/airops-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://app.airops.com/.well-known/security.txt
- group: company
  title: ''
  type: Blog
  url: https://www.airops.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.airops.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.airops.com/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://app.airops.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airops.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airops.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/airopshq
- group: operate
  title: ''
  type: Support
  url: https://university.airops.com/
- group: commercial
  href: https://artifacts.apis.io/airops/terms/airops-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airops-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airops/privacy/airops-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airops-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airops/eligibility/airops-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airops-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/airops/ai-preferences/airops-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/airops-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/airops/data-license/airops-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/airops-data-license.yml
created: '2026-07-17'
description: AirOps is a growth platform for AI search and answer engine optimization (AEO) that helps brands measure and improve their visibility across AI assistants and search engines including ChatGPT, Perplexity, Gemini, Claude, and Google. The platform pairs Insights (citation tracking, share-of-voice, sentiment, and competitor intelligence) with Action (Playbooks, Workflows, Grids, and Campaigns that draft and ship content at scale) and Context (Brand Kits and Knowledge Bases). AirOps exposes a public REST API at api.airops.com for executing Workflows/Apps, managing Knowledge Bases, and pulling AEO analytics, a hosted Model Context Protocol (MCP) server at app.airops.com/mcp with roughly ninety tools, incoming webhook triggers, and first-party JavaScript and Python SDKs. It was surfaced as a portfolio company of Greylock and enriched into the API Evangelist network.
finops:
- has_sources: true
  method: derived
  name: AirOps Finops
  primary_unit: ''
  service_category: ''
  slug: airops-finops
  template: true
image: https://cdn.prod.website-files.com/61fae48cb5979577435753f6/69fe76ac41d8f24a95a59e72_1200x630-Homepage.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at app.airops.com over HTTP.
  name: AirOps MCP Server
  slug: airops
modified: '2026-09-16'
name: AirOps
nav: Providers
network: true
overview: 'AirOps publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Agent API, Analytics API, Answers API, and 15 more. Tagged areas include Company, Application, Artificial Intelligence, Content, and SEO.


  The AirOps catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AirOps'' developer surface includes documentation, API reference, getting-started guide, authentication, changelog, sandbox, engineering blog, and 39 more developer resources.'
plans:
- name: AirOps Plans Pricing
  plan_count: 3
  slug: airops-plans-pricing
- name: AirOps Price Estimates
  plan_count: 0
  slug: airops-price-estimates
random_paper: 4
rate_limits:
- limit_count: 0
  name: AirOps Rate Limits
  slug: airops-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: AirOps API Rules
  rule_count: 54
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 12
  slug: airops-rules
scopes:
- name: AirOps Scopes
  scope_count: 4
  slug: airops-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 64.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.33
      facet: regulatory
      mean: 15.1
      score: 37.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.48
  coverage:
    artifact_dirs: 42
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 55.7
    developer_ergonomics: 78.6
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 64.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/airops/airops-2026-07-25T195431.png
security:
- kind: authentication
  name: AirOps Authentication
  slug: airops-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: AirOps Domain Security
  slug: airops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AirOps Vulnerability Disclosure
  slug: airops-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: aeo-data-guide
  slug: airops-aeo-data-guide
- name: aeo-opportunities
  slug: airops-aeo-opportunities
- name: content-quality-report
  slug: airops-content-quality-report
- name: create-blog
  slug: airops-create-blog
- name: create-comparison
  slug: airops-create-comparison
- name: create-listicle
  slug: airops-create-listicle
- name: refresh-content
  slug: airops-refresh-content
slug: airops
tags:
- Company
- Application
- Artificial Intelligence
- Content
- SEO
- Answer Engine Optimization
- Generative Engine Optimization
- Workflows
- MCP
- Analytics
- Agent Skills
- OpenAPI
- Knowledge Base
- Content Marketing
- Citations
website: https://www.airops.com/
---
