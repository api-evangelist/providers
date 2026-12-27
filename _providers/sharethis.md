---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, unauthenticated GET endpoint returning aggregate social sharing metrics for any URL — clicks and shares broken out per network (facebook, twitter, linkedin, pinterest, whatsapp and dozens more
  name: ShareThis Social Share Count API
  slug: sharethis-social-share-count-api
- description: 'First-party remote Model Context Protocol server letting AI assistants create and manage ShareThis properties, validate domain ownership, configure apps and inspect live app output. JSON-RPC 2.0 over '
  name: ShareThis MCP Server
  slug: sharethis-mcp-server
- baseURL: https://platform-api.sharethis.com/v2.0
  baseurl_source: declared
  description: Generates the "Key Observations" summary for the Sharing Intelligence Overview page from a compact, pre-aggregated metrics payload. The OpenAI key stays server-side.
  name: ShareThis AI Summary API
  phrasing_intents:
  - id: postGenerateAiSummary
    intent: Get AI summary of a property's sharing metrics
    question: What are the key observations from a property's social sharing metrics?
  phrasing_ops: 1
  slug: sharethis-ai-summary-api
- baseURL: https://platform-api.sharethis.com/v2.0
  baseurl_source: declared
  description: ShareThis apps attached to a property
  name: ShareThis Apps API
  phrasing_intents:
  - id: postPropertiesByPropertyIdApps
    intent: Create or update a website app
    question: How do I install a share or comment app on my site?
  - id: listPropertyApps
    intent: List apps on a property
    question: Which apps are enabled on my property?
  - id: getPropertyApp
    intent: Get an app's configuration on a property
    question: How do I see the configuration of one app on a property?
  - id: deletePropertyApp
    intent: Remove an app from a property
    question: How do I remove an app from my website property?
  phrasing_ops: 4
  slug: sharethis-apps-api
- baseURL: https://platform-api.sharethis.com/v2.0
  baseurl_source: declared
  description: Audience analytics for the Sharing Intelligence page.
  name: ShareThis Audience API
  phrasing_intents:
  - id: postAudiencePageviews
    intent: Get total pageviews for a property
    question: How many total pageviews has my website had over a date range?
  phrasing_ops: 1
  slug: sharethis-audience-api
- baseURL: https://platform-api.sharethis.com/v2.0
  baseurl_source: declared
  description: Managing user authentication
  name: ShareThis Authentication API
  phrasing_intents:
  - id: postAuthLogin
    intent: Log in and get an access token
    question: How do I get a short-lived JWT to use the ShareThis Platform?
  phrasing_ops: 1
  slug: sharethis-authentication-api
- baseURL: https://platform-api.sharethis.com/v2.0
  baseurl_source: declared
  description: Manage machine-to-machine (client_credentials) OAuth credentials for the authenticated account. Create a client to receive a client_id and a client_secret (shown once), then exchange them at /v2.0/mcp
  name: ShareThis OAuth Clients API
  phrasing_intents:
  - id: postOauthClients
    intent: Create an OAuth client
    question: How do I generate machine-to-machine credentials for my account?
  - id: getOauthClients
    intent: List OAuth clients
    question: Which OAuth clients does my account own?
  - id: deleteOauthClientsByClientId
    intent: Delete an OAuth client
    question: How do I revoke an OAuth client I no longer use?
  phrasing_ops: 3
  slug: sharethis-oauth-clients-api
- baseURL: https://platform-api.sharethis.com/v2.0
  baseurl_source: declared
  description: Managing properties. A Property represents a single website or domain and is used to configure and manage multiple apps under that domain.
  name: ShareThis Properties API
  phrasing_intents:
  - id: postProperties
    intent: Create a website property
    question: How do I add a new website to my ShareThis account?
  - id: getProperties
    intent: List my website properties
    question: Which websites have I added to my account?
  - id: getPropertiesByPropertyId
    intent: Get a website property
    question: How do I look up one property by its ID?
  - id: postPropertiesByPropertyIdValidate
    intent: Verify a website property
    question: How do I prove I own a website property?
  phrasing_ops: 4
  slug: sharethis-properties-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/sharethis/capabilities/sharethis-capability-edges.yml
  title: ShareThis Business Capability Map
  type: CapabilityMap
  url: capabilities/sharethis-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/sharethis/overlays/sharethis-platform-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sharethis-platform-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/sharethis/security/sharethis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharethis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sharethis.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sharethis.com/platform-api/
- group: docs
  title: ''
  type: Documentation
  url: https://sharethis.com/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://sharethis.com/platform-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://sharethis.com/mcp/
- group: operate
  title: ''
  type: Support
  url: https://sharethis.com/support/
- group: company
  title: ''
  type: Blog
  url: https://sharethis.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://sharethis.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sharethis-github
- group: start
  title: ''
  type: SignUp
  url: https://platform.sharethis.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sharethis.com/publisher-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sharethis.com/privacy/
- group: build
  href: https://artifacts.apis.io/sharethis/packages/sharethis-packages.yml
  title: ''
  type: Packages
  url: packages/sharethis-packages.yml
- group: build
  href: https://artifacts.apis.io/sharethis/packages/sharethis-packages.yml
  title: ''
  type: SDKs
  url: packages/sharethis-packages.yml
- group: agent
  href: https://artifacts.apis.io/sharethis/well-known/sharethis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sharethis-well-known.yml
- group: agent
  href: https://artifacts.apis.io/sharethis/llms/sharethis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sharethis-llms.txt
- group: design
  href: https://artifacts.apis.io/sharethis/conformance/sharethis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sharethis-conformance.yml
- group: design
  href: https://artifacts.apis.io/sharethis/lifecycle/sharethis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sharethis-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/sharethis/scopes/sharethis-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sharethis-scopes.yml
- group: auth
  href: https://artifacts.apis.io/sharethis/authentication/sharethis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sharethis-authentication.yml
- group: design
  href: https://artifacts.apis.io/sharethis/conventions/sharethis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sharethis-conventions.yml
- group: design
  href: https://artifacts.apis.io/sharethis/components/sharethis-components.yml
  title: ''
  type: Components
  url: components/sharethis-components.yml
- group: design
  href: https://artifacts.apis.io/sharethis/data-model/sharethis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sharethis-data-model.yml
- group: design
  href: https://artifacts.apis.io/sharethis/errors/sharethis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sharethis-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/sharethis/plans/sharethis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sharethis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sharethis/rate-limits/sharethis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sharethis-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/sharethis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sharethis/mcp/sharethis-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sharethis-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/sharethis/terms/sharethis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sharethis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sharethis/privacy/sharethis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sharethis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sharethis/eligibility/sharethis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sharethis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sharethis/ai-preferences/sharethis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sharethis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sharethis/data-license/sharethis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sharethis-data-license.yml
created: '2026-08-27'
description: ShareThis is a Palo Alto, California website-tools and audience-data company, founded in 2007 and now operating as a brand of Predactiv following the 2024 corporate rebrand. Its share, follow, reaction, image and video buttons are embedded across millions of publisher sites via a single sharethis.js loader, and the resulting real-time sharing behavior feeds the company's audience, analytics and targeting data products. For developers ShareThis publishes an OpenAPI 3.0.3-described Platform API for managing properties, app configurations, OAuth clients and AI summaries, an unauthenticated Social Share Count API, and a remote Model Context Protocol server at mcp.sharethis.com that exposes property and app management to AI agents over OAuth.
finops:
- has_sources: true
  method: derived
  name: ShareThis Finops
  primary_unit: ''
  service_category: ''
  slug: sharethis-finops
  template: true
image: https://sharethis-com.imgix.net/uploads/2016/08/favicon.png
layout: provider
mcp_servers:
- description: First-party remote Model Context Protocol server that exposes ShareThis property and app management to AI assistants. Documented on ShareThis's own site at https://sharethis.com/mcp/ and served from m
  name: ShareThis MCP
  slug: sharethis-mcp
modified: '2026-08-27'
name: ShareThis
nav: Providers
network: true
overview: 'ShareThis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including AI Summary API, Apps API, Audience API, and 5 more. Tagged areas include Company, Social Sharing, Website Tools, Audience Data, and AdTech.


  The ShareThis catalog on APIs.io includes 1 Spectral governance ruleset.


  ShareThis'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 29 more developer resources.'
plans:
- name: ShareThis Plans Pricing
  plan_count: 1
  slug: sharethis-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: ShareThis Rate Limits
  slug: sharethis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: ShareThis API Rules
  rule_count: 54
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 5
  slug: sharethis-rules
scopes:
- name: ShareThis Scopes
  scope_count: 1
  slug: sharethis-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 48.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.65
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 57.0
    developer_ergonomics: 64.5
    discoverability: 68.3
    operational_transparency: 4.8
  previous_composite: 51.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/sharethis/sharethis-2026-09-02T155116.png
security:
- kind: authentication
  name: ShareThis Authentication
  slug: sharethis-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: ShareThis Domain Security
  slug: sharethis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: sharethis-configure-buttons
  slug: sharethis-configure-buttons
  url: https://artifacts.apis.io/sharethis/skills/sharethis-configure-buttons.md
- name: sharethis-onboard-property
  slug: sharethis-onboard-property
  url: https://artifacts.apis.io/sharethis/skills/sharethis-onboard-property.md
- name: sharethis-share-counts
  slug: sharethis-share-counts
  url: https://artifacts.apis.io/sharethis/skills/sharethis-share-counts.md
slug: sharethis
tags:
- Company
- Social Sharing
- Website Tools
- Audience Data
- AdTech
- Analytics
- Consent Management
- Publishing
- MCP
website: https://sharethis.com/
---
