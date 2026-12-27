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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 5
  name: Clousd Agentic Access
  operation_count: 78
  slug: clousd-com-agentic-access
  summary_line: 78 operations · 45 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.clousd.com/v1
  baseurl_source: declared
  description: The Account API from Clousd — 5 operation(s) for account.
  name: Clousd Account API
  slug: clousd-com-account-api
- baseURL: https://api.clousd.com/v1
  baseurl_source: declared
  description: The ADB API from Clousd — 1 operation(s) for adb.
  name: Clousd ADB API
  slug: clousd-com-adb-api
- baseURL: https://api.clousd.com/v1
  baseurl_source: declared
  description: The AI agents API from Clousd — 3 operation(s) for ai agents.
  name: Clousd AI agents API
  slug: clousd-com-ai-agents-api
- baseURL: https://api.clousd.com/v1
  baseurl_source: declared
  description: The Apps API from Clousd — 4 operation(s) for apps.
  name: Clousd Apps API
  slug: clousd-com-apps-api
- baseURL: https://api.clousd.com/v1
  baseurl_source: declared
  description: The Devices API from Clousd — 14 operation(s) for devices.
  name: Clousd Devices API
  slug: clousd-com-devices-api
- baseURL: https://api.clousd.com/v1
  baseurl_source: declared
  description: The Files and media API from Clousd — 6 operation(s) for files and media.
  name: Clousd Files and media API
  slug: clousd-com-files-and-media-api
- baseURL: https://api.clousd.com/v1
  baseurl_source: declared
  description: The Network API from Clousd — 2 operation(s) for network.
  name: Clousd Network API
  slug: clousd-com-network-api
- baseURL: https://api.clousd.com/v1
  baseurl_source: declared
  description: The Screen and input API from Clousd — 6 operation(s) for screen and input.
  name: Clousd Screen and input API
  slug: clousd-com-screen-and-input-api
- baseURL: https://api.clousd.com/v1
  baseurl_source: declared
  description: The Tasks API from Clousd — 16 operation(s) for tasks.
  name: Clousd Tasks API
  slug: clousd-com-tasks-api
- baseURL: https://api.clousd.com/v1
  baseurl_source: declared
  description: The Webhooks API from Clousd — 6 operation(s) for webhooks.
  name: Clousd Webhooks API
  slug: clousd-com-webhooks-api
artifact_total: 34
common:
- group: other
  href: https://artifacts.apis.io/clousd-com/capabilities/clousd-com-capability-edges.yml
  title: Clousd Business Capability Map
  type: CapabilityMap
  url: capabilities/clousd-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clousd-com/agentic-access/clousd-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clousd-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clousd-com/rate-limits/clousd-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clousd-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clousd-com/plans/clousd-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clousd-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clousd-com/rules/clousd-com-rules.yml
  title: ''
  type: Spectral
  url: rules/clousd-com-rules.yml
- group: design
  href: https://artifacts.apis.io/clousd-com/json-ld/clousd-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clousd-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/clousd-com/vocabulary/clousd-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clousd-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clousd-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clousd-com/data-model/clousd-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clousd-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/clousd-com/cli/clousd-com-cli.yml
  title: ''
  type: CLI
  url: cli/clousd-com-cli.yml
- group: design
  href: https://artifacts.apis.io/clousd-com/conventions/clousd-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clousd-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/clousd-com/conventions/clousd-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clousd-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clousd-com/scopes/clousd-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clousd-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/clousd-com/lifecycle/clousd-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/clousd-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clousd-com/lifecycle/clousd-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clousd-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clousd-com/errors/clousd-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clousd-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clousd-com/conformance/clousd-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clousd-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/clousd-com/overlays/clousd-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clousd-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clousd-com/llms/clousd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clousd-com-llms.txt
- group: build
  href: https://artifacts.apis.io/clousd-com/mcp/clousd-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clousd-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clousd-com/mcp/clousd-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clousd-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/clousd-com/well-known/clousd-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clousd-com-security.txt
- group: agent
  href: https://artifacts.apis.io/clousd-com/well-known/clousd-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clousd-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/clousd-com/hosts/clousd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clousd-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/clousd-com/packages/clousd-com-packages.yml
  title: ''
  type: SDKs
  url: packages/clousd-com-packages.yml
- group: build
  href: https://artifacts.apis.io/clousd-com/packages/clousd-com-packages.yml
  title: ''
  type: Packages
  url: packages/clousd-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://clousd.com/solutions/security/
- group: auth
  href: https://artifacts.apis.io/clousd-com/authentication/clousd-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clousd-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clousd-com/security/clousd-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clousd-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clousd-com/security/clousd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clousd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clousd.com/
- group: docs
  title: ''
  type: Documentation
  url: https://clousd.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://clousd.com/docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://clousd.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://clousd.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://clousd.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://clousd.com/signup/?plan=free
- group: start
  title: ''
  type: Login
  url: https://clousd.com/login/
- group: operate
  title: ''
  type: Support
  url: https://clousd.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Clousd-Android
- group: operate
  title: ''
  type: StatusPage
  url: https://clousd.com/status/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clousd.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clousd.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/clousd-com/terms/clousd-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clousd-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clousd-com/privacy/clousd-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clousd-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clousd-com/eligibility/clousd-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clousd-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clousd-com/ai-preferences/clousd-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clousd-com-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/clousd-android/clousd-sdk
created: '2026-11-04'
description: Clousd (operated by Wisella AI LLC) provides cloud Android phones that can be run from the browser, a REST API or MCP. It gives AI agents a real Android phone, and supports app testing and QA on Android 12 to 17 with devices online in 45 countries, live observability (screen, screenshots, UI tree), a hosted MCP server, an open-source Python SDK and an agent skill, billed by the minute with a free plan.
image: https://clousd.com/apple-touch-icon.png
json_schemas:
- name: Action
  property_count: 13
  slug: clousd-com-action
- name: App
  property_count: 6
  slug: clousd-com-app
- name: Device
  property_count: 5
  slug: clousd-com-device
- name: Exit
  property_count: 8
  slug: clousd-com-exit
- name: Health
  property_count: 4
  slug: clousd-com-health
- name: Observation
  property_count: 9
  slug: clousd-com-observation
- name: Run
  property_count: 16
  slug: clousd-com-run
- name: StreamStats
  property_count: 16
  slug: clousd-com-stream-stats
jsonld:
- class_count: 16
  name: Clousd Com Context
  property_count: 111
  slug: clousd-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.clousd.com requiring OAuth; 11 tools listed.
  name: Clousd MCP server
  slug: io-github-clousd-android-clousd-mcp
modified: '2026-11-04'
name: Clousd
nav: Providers
network: true
overview: 'Clousd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, ADB API, AI agents API, and 7 more. Tagged areas include Company, Android, Cloud Phones, AI Agents, and MCP.


  The Clousd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clousd''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 41 more developer resources.'
plans:
- name: Clousd Plans Pricing
  plan_count: 6
  slug: clousd-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: Clousd Rate Limits
  slug: clousd-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Clousd API Rules
  rule_count: 35
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 3
  slug: clousd-com-rules
scopes:
- name: Clousd Scopes
  scope_count: 2
  slug: clousd-com-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 68.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.26
  coverage:
    artifact_dirs: 36
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 64.4
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Clousd Authentication
  slug: clousd-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Clousd Domain Security
  slug: clousd-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clousd Vulnerability Disclosure
  slug: clousd-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: clousd
  slug: clousd-com-clousd
  url: https://artifacts.apis.io/clousd-com/skills/clousd-com-clousd.md
- name: drive-the-screen
  slug: clousd-com-drive-the-screen
  url: https://artifacts.apis.io/clousd-com/skills/clousd-com-drive-the-screen.md
- name: install-an-app-on-phones
  slug: clousd-com-install-an-app-on-phones
  url: https://artifacts.apis.io/clousd-com/skills/clousd-com-install-an-app-on-phones.md
- name: receive-run-webhooks
  slug: clousd-com-receive-run-webhooks
  url: https://artifacts.apis.io/clousd-com/skills/clousd-com-receive-run-webhooks.md
- name: run-a-task-on-phones
  slug: clousd-com-run-a-task-on-phones
  url: https://artifacts.apis.io/clousd-com/skills/clousd-com-run-a-task-on-phones.md
- name: schedule-a-recurring-task
  slug: clousd-com-schedule-a-recurring-task
  url: https://artifacts.apis.io/clousd-com/skills/clousd-com-schedule-a-recurring-task.md
slug: clousd-com
tags:
- Company
- Android
- Cloud Phones
- AI Agents
- MCP
- Mobile Testing
- QA
- Emulators
website: https://clousd.com/
---
