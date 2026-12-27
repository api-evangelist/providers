---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: intentdocs-com Agentic Access
  operation_count: 28
  slug: intentdocs-com-agentic-access
  summary_line: 28 operations · 14 acting
api_count: 1
apis:
- baseURL: https://intentdocs.com
  baseurl_source: declared
  description: Authentication and project discovery for CLI tools like intentdocs-cli
  name: intentdocs-com CLI API
  phrasing_intents:
  - id: createCliAuthRequest
    intent: Start a CLI login flow
    question: How do I start the CLI login process?
  - id: pollCliAuthStatus
    intent: Poll a CLI auth request
    question: Has the user approved my CLI login request yet?
  - id: approveCliAuthRequest
    intent: Approve a CLI auth request
    question: How do I approve a pending CLI login request from the browser?
  - id: listCliProjects
    intent: List projects for the CLI
    question: Which projects does the authenticated user own?
  - id: listCliProjectMaps
    intent: List story maps for a project
    question: What story maps exist in a project?
  phrasing_ops: 5
  slug: intentdocs-com-cli-api
- baseURL: https://intentdocs.com
  baseurl_source: declared
  description: Model Context Protocol endpoint for AI development tools (Claude Code, Cursor, etc.)
  name: intentdocs-com MCP API
  phrasing_intents:
  - id: mcpPost
    intent: Send story map edits to the MCP server
    question: How does an AI editor send story map changes back to the MCP server?
  - id: mcpGet
    intent: Stream story map updates over Server-Sent Events
    question: How does a story map editor receive live updates from the MCP server?
  - id: mcpDelete
    intent: Gracefully shut down an MCP connection
    question: How do I tell the MCP server I'm disconnecting?
  phrasing_ops: 3
  slug: intentdocs-com-mcp-api
- baseURL: https://intentdocs.com
  baseurl_source: declared
  description: OAuth 2.1 authorization and token endpoints
  name: intentdocs-com OAuth API
  phrasing_intents:
  - id: oauthAuthorizeGet
    intent: Start the OAuth 2.1 authorization flow
    question: How do I begin the OAuth 2.1 authorization code flow?
  - id: oauthAuthorizePost
    intent: Start OAuth 2.1 authorization with a POST body
    question: Can I send OAuth 2.1 authorization parameters in a request body?
  - id: oauthToken
    intent: Exchange an authorization code for a token
    question: How do I turn an authorization code into an access token?
  - id: oauthTokenOptions
    intent: Preflight the token endpoint for CORS
    question: What CORS preflight does the token endpoint accept?
  - id: oauthRegister
    intent: Register a new OAuth client dynamically
    question: How do I register a new OAuth client and get its credentials?
  - id: oauthRegisterOptions
    intent: Preflight the registration endpoint for CORS
    question: What CORS preflight does the registration endpoint accept?
  - id: oauthServerMetadata
    intent: Get OAuth 2.1 server metadata
    question: Where are the OAuth 2.1 authorization and token endpoints published?
  - id: oauthResourceMetadata
    intent: Get metadata for OAuth-protected resources
    question: Which endpoint does the protected resource metadata point to?
  phrasing_ops: 8
  slug: intentdocs-com-oauth-api
- baseURL: https://intentdocs.com
  baseurl_source: declared
  description: Sync API for external tools to read/write story maps, log activities, and report progress
  name: intentdocs-com Sync API
  phrasing_intents:
  - id: listStories
    intent: List stories in a story map
    question: Which user stories are in my story map?
  - id: createStories
    intent: Create stories in a story map
    question: How do I bulk add new user stories to a story map?
  - id: updateStories
    intent: Update story status and metadata
    question: How do I mark several stories as done and add notes to them?
  - id: getStoryMapContext
    intent: Get a story map as INTENT.md
    question: Can I export my story map as an INTENT.md document for AI tools?
  - id: getRecentActivity
    intent: List recent activity on a story map
    question: What has happened on my story map recently?
  - id: logActivity
    intent: Log an activity event on a story map
    question: How do I record a custom event on a story map?
  - id: getBuildOrder
    intent: Get the story build order
    question: What order should I implement the stories in?
  - id: updateBuildOrder
    intent: Set the story build sequence
    question: How do I override the suggested story build order?
  phrasing_ops: 12
  slug: intentdocs-com-sync-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/intentdocs-com/capabilities/intentdocs-com-capability-edges.yml
  title: intentdocs-com Business Capability Map
  type: CapabilityMap
  url: capabilities/intentdocs-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/intentdocs-com/agentic-access/intentdocs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/intentdocs-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/intentdocs-com/rules/intentdocs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/intentdocs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/intentdocs-com/json-ld/intentdocs-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/intentdocs-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/intentdocs-com/vocabulary/intentdocs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/intentdocs-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/intentdocs-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/intentdocs-com/data-model/intentdocs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intentdocs-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/intentdocs-com/lifecycle/intentdocs-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/intentdocs-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/intentdocs-com/lifecycle/intentdocs-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/intentdocs-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/intentdocs-com/errors/intentdocs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/intentdocs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/intentdocs-com/conformance/intentdocs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intentdocs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intentdocs-com/well-known/intentdocs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intentdocs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/intentdocs-com/hosts/intentdocs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intentdocs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/intentdocs-com/vendors/intentdocs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intentdocs-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/intentdocs-com/packages/intentdocs-com-packages.yml
  title: ''
  type: SDKs
  url: packages/intentdocs-com-packages.yml
- group: build
  href: https://artifacts.apis.io/intentdocs-com/packages/intentdocs-com-packages.yml
  title: ''
  type: Packages
  url: packages/intentdocs-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.intentdocs.com/sign-in
- group: auth
  href: https://artifacts.apis.io/intentdocs-com/scopes/intentdocs-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/intentdocs-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/intentdocs-com/authentication/intentdocs-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intentdocs-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/intentdocs-com/security/intentdocs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intentdocs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intentdocs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.intentdocs.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.intentdocs.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.intentdocs.com/connect
- group: operate
  title: ''
  type: Support
  url: https://www.intentdocs.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.intentdocs.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.intentdocs.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intentdocs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intentdocs.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/intentdocs
- group: commercial
  href: https://artifacts.apis.io/intentdocs-com/terms/intentdocs-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intentdocs-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intentdocs-com/privacy/intentdocs-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intentdocs-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/intentdocs-com/eligibility/intentdocs-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/intentdocs-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/intentdocs-com/ai-preferences/intentdocs-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/intentdocs-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/intentdocs-com/data-license/intentdocs-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/intentdocs-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/intentdocs/cursor-plugin
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.intentdocs.com/api/mcp
  - status: 200
    url: https://intentdocs.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: IntentDocs turns your app idea into a spec your AI coding agent builds exactly to, one story at a time, and shows you proof each piece works. It is a spec‑driven development platform for AI coding agents, letting you generate structured specs from an AI interview, connect Claude Code, Cursor, or any MCP client over MCP, and get an audit trail of what was built versus what was planned. You can start for free and build your first story without a credit card.
image: https://www.intentdocs.com/opengraph-image-1b0us4?eb1d209e5ae11439
json_schemas:
- name: AcceptanceCriterion
  property_count: 9
  slug: intentdocs-com-acceptance-criterion
- name: BuildOrderStory
  property_count: 9
  slug: intentdocs-com-build-order-story
- name: Decision
  property_count: 6
  slug: intentdocs-com-decision
- name: Story
  property_count: 15
  slug: intentdocs-com-story
jsonld:
- class_count: 5
  name: Intentdocs Com Context
  property_count: 28
  slug: intentdocs-com-context
layout: provider
modified: '2026-10-30'
name: intentdocs-com
nav: Providers
network: true
overview: 'intentdocs-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including CLI API, MCP API, OAuth API, and 1 more. Tagged areas include Company, Artificial Intelligence, Spec-Driven, Platform, and Automation.


  The intentdocs-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  intentdocs-com''s developer surface includes authentication, documentation, getting-started guide, support, engineering blog, pricing, and 30 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: intentdocs-com API Rules
  rule_count: 14
  severity_counts:
    error: 9
    hint: 0
    info: 3
    warn: 2
  slug: intentdocs-com-rules
scopes:
- name: intentdocs-com Scopes
  scope_count: 6
  slug: intentdocs-com-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.46
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 68.6
    developer_ergonomics: 62.1
    discoverability: 66.1
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/intentdocs-com/intentdocs-com-2026-11-03T133924.png
security:
- kind: authentication
  name: intentdocs-com Authentication
  slug: intentdocs-com-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: intentdocs-com Domain Security
  slug: intentdocs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: intentdocs-com-cli-auth
  slug: intentdocs-com-cli-auth
  url: https://artifacts.apis.io/intentdocs-com/skills/intentdocs-com-cli-auth.md
slug: intentdocs-com
tags:
- Company
- Artificial Intelligence
- Spec-Driven
- Platform
- Automation
- Low-Code
website: https://intentdocs.com/
---
