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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 2
  name: Ploid Agentic Access
  operation_count: 31
  slug: ploid-agentic-access
  summary_line: 31 operations · 12 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'Ploid''s hosted Streamable HTTP MCP server at https://api.ploid.com/mcp, protected by OAuth 2.1 (RFC 9728 protected-resource metadata, dynamic client registration, PKCE S256) and scoped to an approved '
  name: Ploid MCP Server
  slug: ploid-mcp-server
- baseURL: https://api.ploid.com
  baseurl_source: declared
  description: The Account API from Ploid — 4 operation(s) for account.
  name: Ploid Account API
  phrasing_intents:
  - id: getCredits
    intent: Check my workspace ACU balance and budget
    question: How many ACUs are left on my workspace budget?
  - id: getAccountUsage
    intent: See my workspace's ACU usage
    question: How many ACUs has my workspace used so far?
  - id: getAccountProfile
    intent: Get my own profile
    question: What profile details are stored for the signed-in user?
  - id: updateAccountProfile
    intent: Update my own profile
    question: How do I change my profile photo and links?
  - id: revokeCurrentApiKey
    intent: Revoke the API key I'm calling with
    question: How do I invalidate the API key I'm using right now?
  phrasing_ops: 5
  slug: ploid-account-api
- baseURL: https://api.ploid.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Discovery API from Ploid — 1 operation(s) for discovery.
  name: Ploid Discovery API
  phrasing_intents:
  - id: getOpenApiDocument
    intent: Download the OpenAPI document
    question: Where can I download the OpenAPI 3.1 contract for Ploid?
  phrasing_ops: 1
  slug: ploid-discovery-api
- baseURL: https://api.ploid.com
  baseurl_source: declared
  description: The Enrichment API from Ploid — 1 operation(s) for enrichment.
  name: Ploid Enrichment API
  phrasing_intents:
  - id: enrichPerson
    intent: Resolve contact fields for a person
    question: How do I get a person's work email from their LinkedIn profile?
  phrasing_ops: 1
  slug: ploid-enrichment-api
- baseURL: https://api.ploid.com
  baseurl_source: declared
  description: The Harness API from Ploid — 2 operation(s) for harness.
  name: Ploid Harness API
  phrasing_intents:
  - id: getHarnessContext
    intent: Load my bounded memory context
    question: What Ploid user, company and memory context does my agent runtime see?
  - id: createHarnessChatCompletion
    intent: Run a bounded model request
    question: How do I send a bounded model request to Ploid?
  phrasing_ops: 2
  slug: ploid-harness-api
- baseURL: https://api.ploid.com
  baseurl_source: declared
  description: The Monitors API from Ploid — 7 operation(s) for monitors.
  name: Ploid Monitors API
  phrasing_intents:
  - id: compileMonitor
    intent: Preview a monitor plan and output schema
    question: How do I see what a social monitor will target before I create it?
  - id: createMonitor
    intent: Create a social monitor
    question: How do I start a monitor on LinkedIn, X, Instagram and TikTok?
  - id: listMonitors
    intent: List social monitors
    question: Which social monitors have I created?
  - id: getMonitor
    intent: Get a monitor
    question: What query and schedule does a particular monitor use?
  - id: updateMonitor
    intent: Update, pause or resume a monitor
    question: How do I pause a monitor without deleting it?
  - id: deleteMonitor
    intent: Delete a monitor
    question: How do I stop and disable a monitor?
  - id: runMonitor
    intent: Trigger a monitor run now
    question: Can I run a monitor immediately instead of waiting for its schedule?
  - id: listMonitorRuns
    intent: List a monitor's runs
    question: What runs has a monitor completed?
  phrasing_ops: 10
  slug: ploid-monitors-api
- baseURL: https://api.ploid.com
  baseurl_source: declared
  description: The People API from Ploid — 2 operation(s) for people.
  name: Ploid People API
  phrasing_intents:
  - id: getPerson
    intent: Resolve a deep person profile
    question: How do I get a reviewed deep profile for a person?
  - id: getPersonRun
    intent: Poll a deep person profile run
    question: How do I check whether a deep person profile run has finished?
  - id: cancelPersonRun
    intent: Cancel a deep person profile run
    question: Can I cancel a deep person profile run that is still in progress?
  phrasing_ops: 3
  slug: ploid-people-api
- baseURL: https://api.ploid.com
  baseurl_source: declared
  description: The Search API from Ploid — 2 operation(s) for search.
  name: Ploid Search API
  phrasing_intents:
  - id: syncPeopleSearch
    intent: Search people with a query and filters
    question: How do I find people matching a name and company?
  - id: resolvePerson
    intent: Identify a person from a name and clues
    question: How do I find the right person from a full name and company?
  phrasing_ops: 2
  slug: ploid-search-api
- baseURL: https://api.ploid.com
  baseurl_source: declared
  description: The Social API from Ploid — 1 operation(s) for social.
  name: Ploid Social API
  phrasing_intents:
  - id: enrichSocialProfile
    intent: Resolve a public social profile
    question: How do I get a public profile from a handle or URL?
  phrasing_ops: 1
  slug: ploid-social-api
- baseURL: https://api.ploid.com/mcp
  baseurl_source: declared
  description: The Linked In API from Ploid — 6 operation(s) for linked in.
  name: Ploid Linked In API
  phrasing_intents:
  - id: getLinkedInProfile
    intent: Look up a LinkedIn profile
    question: How do I get a person's LinkedIn profile from their URL or handle?
  - id: searchLinkedInPeople
    intent: Search LinkedIn people
    question: How do I find LinkedIn profiles by keywords, location or title?
  - id: listLinkedInPosts
    intent: List recent posts from a LinkedIn profile
    question: How do I see the latest posts from a LinkedIn profile?
  - id: listLinkedInProfileComments
    intent: List comments on a LinkedIn profile
    question: How do I read the comments people left on a LinkedIn profile?
  - id: getLinkedInCompany
    intent: Look up a LinkedIn company
    question: How do I get a company's LinkedIn page by URL?
  - id: listLinkedInCompanyPosts
    intent: List a company's LinkedIn posts
    question: Can I pull a company's LinkedIn posts for my Ploid app?
  phrasing_ops: 6
  slug: ploid-linked-in-api
artifact_total: 52
asyncapis:
- description: ''
  name: Ploid Webhooks
  slug: ploid-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ploid/capabilities/ploid-capability-edges.yml
  title: Ploid Business Capability Map
  type: CapabilityMap
  url: capabilities/ploid-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ploid/agentic-access/ploid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ploid-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ploid/rate-limits/ploid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ploid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ploid/plans/ploid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ploid-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ploid/rules/ploid-rules.yml
  title: ''
  type: Spectral
  url: rules/ploid-rules.yml
- group: design
  href: https://artifacts.apis.io/ploid/json-ld/ploid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ploid-context.jsonld
- group: design
  href: https://artifacts.apis.io/ploid/vocabulary/ploid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ploid-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ploid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ploid/asyncapi/ploid-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ploid-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ploid/data-model/ploid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ploid-data-model.yml
- group: build
  href: https://artifacts.apis.io/ploid/cli/ploid-cli.yml
  title: ''
  type: CLI
  url: cli/ploid-cli.yml
- group: design
  href: https://artifacts.apis.io/ploid/conventions/ploid-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ploid-conventions.yml
- group: design
  href: https://artifacts.apis.io/ploid/conventions/ploid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ploid-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ploid/scopes/ploid-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ploid-scopes.yml
- group: design
  href: https://artifacts.apis.io/ploid/lifecycle/ploid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ploid-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ploid/errors/ploid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ploid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ploid/conformance/ploid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ploid-conformance.yml
- group: other
  href: https://artifacts.apis.io/ploid/overlays/ploid-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ploid-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ploid/llms/ploid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ploid-llms.txt
- group: build
  href: https://artifacts.apis.io/ploid/mcp/ploid-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ploid-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ploid/mcp/ploid-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ploid-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ploid/well-known/ploid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ploid-well-known.yml
- group: other
  href: https://artifacts.apis.io/ploid/hosts/ploid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ploid-hosts.yml
- group: other
  href: https://artifacts.apis.io/ploid/vendors/ploid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ploid-vendors.yml
- group: build
  href: https://artifacts.apis.io/ploid/packages/ploid-packages.yml
  title: ''
  type: SDKs
  url: packages/ploid-packages.yml
- group: build
  href: https://artifacts.apis.io/ploid/packages/ploid-packages.yml
  title: ''
  type: Packages
  url: packages/ploid-packages.yml
- group: auth
  href: https://artifacts.apis.io/ploid/authentication/ploid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ploid-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://ploid.com
- group: auth
  href: https://artifacts.apis.io/ploid/security/ploid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ploid-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ploid.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://ploid.com/documentation/api
- group: start
  title: ''
  type: GettingStarted
  url: https://ploid.com/documentation/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://ploid.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.ploid.com/login
- group: start
  title: ''
  type: SignUp
  url: https://app.ploid.com/login?mode=signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ploidcom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ploid.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ploid.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ploid.com/data-rights
- group: company
  title: ''
  type: About
  url: https://ploid.com/company
- group: other
  title: ''
  type: Subprocessors
  url: https://ploid.com/privacy
- group: commercial
  href: https://artifacts.apis.io/ploid/terms/ploid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ploid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ploid/privacy/ploid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ploid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ploid/eligibility/ploid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ploid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ploid/ai-preferences/ploid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ploid-ai-preferences.yml
created: '2026-10-07'
description: 'Ploid is an applied AI lab building a people search and intelligence platform: a living index of more than two billion people available through a web app, a REST API, a CLI, and a hosted MCP server. The Ploid Public API (OpenAPI 3.1, 31 operations on api.ploid.com) covers synchronous people search, person resolution and evidence-backed person research runs, contact and social enrichment, public LinkedIn reads, monitors, and account usage and credit budgets, metered in ACU credits.'
finops:
- has_sources: true
  method: derived
  name: Ploid Finops
  primary_unit: subscription
  service_category: ''
  slug: ploid-finops
  template: false
image: https://ploid.com/favicon.ico
json_schemas:
- name: AccountCreditsResponse
  property_count: 2
  slug: ploid-account-credits-response
- name: AccountKeyRevocationResponse
  property_count: 2
  slug: ploid-account-key-revocation-response
- name: AccountProfileResponse
  property_count: 2
  slug: ploid-account-profile-response
- name: AccountProfileUpdate
  property_count: 6
  slug: ploid-account-profile-update
- name: AccountUsageResponse
  property_count: 2
  slug: ploid-account-usage-response
- name: EnrichRequest
  property_count: 0
  slug: ploid-enrich-request
- name: EnrichResponse
  property_count: 0
  slug: ploid-enrich-response
- name: HarnessChatCompletionRequest
  property_count: 14
  slug: ploid-harness-chat-completion-request
- name: LinkedInPostsResponse
  property_count: 2
  slug: ploid-linked-in-posts-response
- name: LinkedInProfileResponse
  property_count: 2
  slug: ploid-linked-in-profile-response
- name: LinkedInReadResponse
  property_count: 2
  slug: ploid-linked-in-read-response
- name: LinkedInSearchRequest
  property_count: 3
  slug: ploid-linked-in-search-request
- name: LinkedInSearchResponse
  property_count: 2
  slug: ploid-linked-in-search-response
- name: MonitorCompilation
  property_count: 5
  slug: ploid-monitor-compilation
- name: MonitorCreateRequest
  property_count: 7
  slug: ploid-monitor-create-request
- name: MonitorItem
  property_count: 14
  slug: ploid-monitor-item
- name: MonitorRun
  property_count: 12
  slug: ploid-monitor-run
- name: Monitor
  property_count: 16
  slug: ploid-monitor
- name: MonitorUpdateRequest
  property_count: 8
  slug: ploid-monitor-update-request
- name: PersonResponse
  property_count: 0
  slug: ploid-person-response
- name: ResolveResponse
  property_count: 2
  slug: ploid-resolve-response
- name: SearchHandoffResponse
  property_count: 2
  slug: ploid-search-handoff-response
- name: SocialsRequest
  property_count: 2
  slug: ploid-socials-request
- name: SocialsResponse
  property_count: 2
  slug: ploid-socials-response
- name: SyncSearchRequest
  property_count: 9
  slug: ploid-sync-search-request
- name: SyncSearchResponse
  property_count: 2
  slug: ploid-sync-search-response
jsonld:
- class_count: 56
  name: Ploid Context
  property_count: 169
  slug: ploid-context
layout: provider
mcp_servers:
- description: Ploid's hosted Streamable HTTP MCP server for people research inside ChatGPT, Claude and other remote MCP clients. Connections are scoped to an approved Ploid workspace and consume that workspace's AC
  name: Ploid MCP Server
  slug: ploid
modified: '2026-10-07'
name: Ploid
nav: Providers
network: true
overview: 'Ploid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Discovery API, Enrichment API, and 7 more. Tagged areas include Company, People Data, People Search, Contact Enrichment, and Sales Intelligence.


  The Ploid catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ploid''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Ploid Plans Pricing
  plan_count: 3
  slug: ploid-plans-pricing
- name: Ploid Price Estimates
  plan_count: 0
  slug: ploid-price-estimates
random_paper: 16
rate_limits:
- limit_count: 6
  name: Ploid Rate Limits
  slug: ploid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Ploid API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 2
  slug: ploid-rules
scopes:
- name: Ploid Scopes
  scope_count: 6
  slug: ploid-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 65.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.56
  coverage:
    artifact_dirs: 41
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 35.6
    contract_quality: 72.6
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 65.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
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
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ploid/ploid-2026-10-11T112630.png
security:
- kind: authentication
  name: Ploid Authentication
  slug: ploid-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Ploid Domain Security
  slug: ploid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: enrich-contact-and-social
  slug: ploid-enrich-contact-and-social
  url: https://artifacts.apis.io/ploid/skills/ploid-enrich-contact-and-social.md
- name: manage-budget-and-key
  slug: ploid-manage-budget-and-key
  url: https://artifacts.apis.io/ploid/skills/ploid-manage-budget-and-key.md
- name: research-a-person
  slug: ploid-research-a-person
  url: https://artifacts.apis.io/ploid/skills/ploid-research-a-person.md
- name: search-people
  slug: ploid-search-people
  url: https://artifacts.apis.io/ploid/skills/ploid-search-people.md
slug: ploid
tags:
- Company
- People Data
- People Search
- Contact Enrichment
- Sales Intelligence
- Recruiting
- LinkedIn
- MCP
- Agents
- Data Enrichment
website: https://ploid.com
---
