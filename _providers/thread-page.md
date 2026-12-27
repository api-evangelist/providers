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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: ThreadPage Agentic Access
  operation_count: 62
  slug: thread-page-agentic-access
  summary_line: 62 operations · 37 acting
api_count: 1
apis:
- baseURL: https://thread.page
  baseurl_source: declared
  description: The Endpoint URLs API from ThreadPage — 1 operation(s) for endpoint urls.
  name: ThreadPage Endpoint URLs API
  slug: thread-page-endpoint-urls-api
- baseURL: https://thread.page
  baseurl_source: declared
  description: The Events API from ThreadPage — 8 operation(s) for events.
  name: ThreadPage Events API
  slug: thread-page-events-api
- baseURL: https://thread.page
  baseurl_source: declared
  description: The Integration API API from ThreadPage — 37 operation(s) for integration api.
  name: ThreadPage Integration API
  slug: thread-page-integration-api-api
- baseURL: https://thread.page
  baseurl_source: declared
  description: The Requests API from ThreadPage — 5 operation(s) for requests.
  name: ThreadPage Requests API
  slug: thread-page-requests-api
artifact_total: 23
asyncapis:
- description: ''
  name: Thread Page Webhooks
  slug: thread-page-webhooks
common:
- group: other
  href: https://artifacts.apis.io/thread-page/capabilities/thread-page-capability-edges.yml
  title: ThreadPage Business Capability Map
  type: CapabilityMap
  url: capabilities/thread-page-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thread-page/agentic-access/thread-page-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thread-page-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/thread-page/rate-limits/thread-page-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thread-page-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thread-page/plans/thread-page-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thread-page-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thread-page/rules/thread-page-rules.yml
  title: ''
  type: Spectral
  url: rules/thread-page-rules.yml
- group: design
  href: https://artifacts.apis.io/thread-page/json-ld/thread-page-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thread-page-context.jsonld
- group: design
  href: https://artifacts.apis.io/thread-page/vocabulary/thread-page-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thread-page-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/thread-page/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thread-page/asyncapi/thread-page-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/thread-page-webhooks.yml
- group: design
  href: https://artifacts.apis.io/thread-page/data-model/thread-page-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thread-page-data-model.yml
- group: operate
  href: https://artifacts.apis.io/thread-page/changelog/thread-page-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thread-page-changelog.yml
- group: design
  href: https://artifacts.apis.io/thread-page/conventions/thread-page-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/thread-page-conventions.yml
- group: design
  href: https://artifacts.apis.io/thread-page/conventions/thread-page-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thread-page-conventions.yml
- group: auth
  href: https://artifacts.apis.io/thread-page/authentication/thread-page-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thread-page-authentication.yml
- group: design
  href: https://artifacts.apis.io/thread-page/errors/thread-page-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thread-page-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thread-page/conformance/thread-page-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thread-page-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thread-page/llms/thread-page-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thread-page-llms.txt
- group: build
  href: https://artifacts.apis.io/thread-page/mcp/thread-page-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/thread-page-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/thread-page/mcp/thread-page-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thread-page-mcp.yml
- group: auth
  href: https://artifacts.apis.io/thread-page/well-known/thread-page-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thread-page-security.txt
- group: agent
  href: https://artifacts.apis.io/thread-page/well-known/thread-page-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thread-page-well-known.yml
- group: other
  href: https://artifacts.apis.io/thread-page/hosts/thread-page-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thread-page-hosts.yml
- group: other
  href: https://artifacts.apis.io/thread-page/vendors/thread-page-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thread-page-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://thread.page/help/connections/webhooks
- group: auth
  title: ''
  type: Security
  url: https://thread.page/help/connections/security
- group: company
  title: ''
  type: Newsroom
  url: https://thread.page/community/news
- group: docs
  title: ''
  type: APIReference
  url: https://thread.page/help/connections/changelog
- group: auth
  href: https://artifacts.apis.io/thread-page/security/thread-page-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thread-page-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thread-page/security/thread-page-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thread-page-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thread.page
- group: docs
  title: ''
  type: Documentation
  url: https://thread.page/help/connections/custom
- group: commercial
  title: ''
  type: Pricing
  url: https://thread.page/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thread.page/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thread.page/privacy
- group: operate
  title: ''
  type: Support
  url: https://thread.page/contact
- group: start
  title: ''
  type: SignUp
  url: https://thread.page/app
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ThreadPage
- group: start
  title: ''
  type: DeveloperPortal
  url: https://thread.page/help
- group: commercial
  href: https://artifacts.apis.io/thread-page/terms/thread-page-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thread-page-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thread-page/privacy/thread-page-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thread-page-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thread-page/eligibility/thread-page-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thread-page-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thread-page/ai-preferences/thread-page-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thread-page-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thread-page/data-license/thread-page-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thread-page-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/threadpage/threadpage-companion
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://thread.page/mcp
  - status: 200
    url: https://thread.page
  reason: partner-login
  state: gated
created: '2026-11-06'
description: ThreadPage is a web‑based notes application that organizes each project or client into its own threaded sequence of notes. Users can add text, checklists, tables, images, and files, and share threads with collaborators. Pro plans integrate AI assistants such as Claude Code, ChatGPT or Codex, which can read and augment notes via API keys. The service runs in browsers and offers iOS and Android apps, with free unlimited usage for basic notes and paid tiers for storage and AI features.
image: https://thread.page/og/home-2026-11-02.png
json_schemas:
- name: ConnectionInfo
  property_count: 11
  slug: thread-page-connection-info
- name: Delivery
  property_count: 12
  slug: thread-page-delivery
- name: ExecutorRequest
  property_count: 13
  slug: thread-page-executor-request
- name: InboundChallenge
  property_count: 1
  slug: thread-page-inbound-challenge
- name: InboundOutcome
  property_count: 6
  slug: thread-page-inbound-outcome
- name: Note
  property_count: 22
  slug: thread-page-note
- name: Subscription
  property_count: 14
  slug: thread-page-subscription
- name: Thread
  property_count: 12
  slug: thread-page-thread
jsonld:
- class_count: 120
  name: Thread Page Context
  property_count: 172
  slug: thread-page-context
layout: provider
mcp_servers:
- description: Remote MCP server at thread.page requiring an API key.
  name: ThreadPage MCP Server
  slug: thread-page-mcp-yml
modified: '2026-11-06'
name: ThreadPage
nav: Providers
network: true
overview: 'ThreadPage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Endpoint URLs API, Events API, Integration API, and 1 more. Tagged areas include Notes, Collaboration, Productivity, Artificial Intelligence, and Web App.


  The ThreadPage catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ThreadPage''s developer surface includes changelog, authentication, API reference, documentation, pricing, support, signup flow, and 37 more developer resources.'
plans:
- name: ThreadPage Plans Pricing
  plan_count: 7
  slug: thread-page-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: ThreadPage Rate Limits
  slug: thread-page-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: ThreadPage API Rules
  rule_count: 51
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 10
  slug: thread-page-rules
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.99
  coverage:
    artifact_dirs: 37
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 73.6
    developer_ergonomics: 48.1
    discoverability: 86.7
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ThreadPage Authentication
  slug: thread-page-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ThreadPage Domain Security
  slug: thread-page-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ThreadPage Vulnerability Disclosure
  slug: thread-page-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: notes
  slug: thread-page-notes
  url: https://artifacts.apis.io/thread-page/skills/thread-page-notes.md
slug: thread-page
tags:
- Notes
- Collaboration
- Productivity
- Artificial Intelligence
- Web App
website: https://thread.page
---
