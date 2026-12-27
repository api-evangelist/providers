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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 65.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 5
  name: Phone Harness Agentic Access
  operation_count: 30
  slug: phone-harness-agentic-access
  summary_line: 30 operations · 15 acting · 5 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote MCP server (streamable HTTP, OAuth sign-in with the phone:drive scope or an API key) that gives AI clients tools to start, see, tap, type, swipe, open apps, send iMessages and stop Cloud
  name: Phone Harness MCP Server
  slug: phone-harness-mcp
- baseURL: https://api.phone-harness.com
  baseurl_source: declared
  description: The Account API from Phone Harness, for account.
  name: Phone Harness Account API
  slug: phone-harness-account-api
- baseURL: https://api.phone-harness.com
  baseurl_source: declared
  description: The ADB API from Phone Harness, for adb.
  name: Phone Harness ADB API
  slug: phone-harness-adb-api
- baseURL: https://api.phone-harness.com
  baseurl_source: declared
  description: The History API from Phone Harness, for history.
  name: Phone Harness History API
  slug: phone-harness-history-api
- baseURL: https://api.phone-harness.com
  baseurl_source: declared
  description: The iMessage API from Phone Harness, for imessage.
  name: Phone Harness I Message API
  slug: phone-harness-imessage-api
- baseURL: https://api.phone-harness.com
  baseurl_source: declared
  description: The Phone API from Phone Harness, for phone.
  name: Phone Harness Phone API
  slug: phone-harness-phone-api
- baseURL: https://api.phone-harness.com
  baseurl_source: declared
  description: The Service API from Phone Harness, for service.
  name: Phone Harness Service API
  slug: phone-harness-service-api
- baseURL: https://api.phone-harness.com
  baseurl_source: declared
  description: The Sessions API from Phone Harness, for sessions.
  name: Phone Harness Sessions API
  slug: phone-harness-sessions-api
artifact_total: 28
asyncapis:
- description: ''
  name: Phone Harness Webhooks
  slug: phone-harness-webhooks
common:
- group: build
  href: https://artifacts.apis.io/phone-harness/integrations/phone-harness-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/phone-harness-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/phone-harness/agentic-access/phone-harness-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/phone-harness-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/phone-harness/rate-limits/phone-harness-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/phone-harness-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/phone-harness/plans/phone-harness-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phone-harness-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/phone-harness/rules/phone-harness-rules.yml
  title: ''
  type: Spectral
  url: rules/phone-harness-rules.yml
- group: design
  href: https://artifacts.apis.io/phone-harness/json-ld/phone-harness-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/phone-harness-context.jsonld
- group: design
  href: https://artifacts.apis.io/phone-harness/vocabulary/phone-harness-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phone-harness-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/phone-harness/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/phone-harness/asyncapi/phone-harness-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/phone-harness-webhooks.yml
- group: design
  href: https://artifacts.apis.io/phone-harness/data-model/phone-harness-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phone-harness-data-model.yml
- group: build
  href: https://artifacts.apis.io/phone-harness/cli/phone-harness-cli.yml
  title: ''
  type: CLI
  url: cli/phone-harness-cli.yml
- group: operate
  href: https://artifacts.apis.io/phone-harness/changelog/phone-harness-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/phone-harness-changelog.yml
- group: design
  href: https://artifacts.apis.io/phone-harness/conventions/phone-harness-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/phone-harness-conventions.yml
- group: design
  href: https://artifacts.apis.io/phone-harness/conventions/phone-harness-conventions.yml
  title: ''
  type: Conventions
  url: conventions/phone-harness-conventions.yml
- group: auth
  href: https://artifacts.apis.io/phone-harness/authentication/phone-harness-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phone-harness-authentication.yml
- group: auth
  href: https://artifacts.apis.io/phone-harness/scopes/phone-harness-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/phone-harness-scopes.yml
- group: operate
  href: https://artifacts.apis.io/phone-harness/lifecycle/phone-harness-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/phone-harness-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/phone-harness/lifecycle/phone-harness-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/phone-harness-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/phone-harness/errors/phone-harness-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/phone-harness-problem-types.yml
- group: design
  href: https://artifacts.apis.io/phone-harness/conformance/phone-harness-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phone-harness-conformance.yml
- group: build
  href: https://artifacts.apis.io/phone-harness/mcp/phone-harness-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/phone-harness-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/phone-harness/mcp/phone-harness-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/phone-harness-mcp.yml
- group: agent
  href: https://artifacts.apis.io/phone-harness/well-known/phone-harness-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phone-harness-well-known.yml
- group: other
  href: https://artifacts.apis.io/phone-harness/hosts/phone-harness-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phone-harness-hosts.yml
- group: other
  href: https://artifacts.apis.io/phone-harness/vendors/phone-harness-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/phone-harness-vendors.yml
- group: build
  href: https://artifacts.apis.io/phone-harness/packages/phone-harness-packages.yml
  title: ''
  type: SDKs
  url: packages/phone-harness-packages.yml
- group: build
  href: https://artifacts.apis.io/phone-harness/packages/phone-harness-packages.yml
  title: ''
  type: Packages
  url: packages/phone-harness-packages.yml
- group: auth
  href: https://artifacts.apis.io/phone-harness/security/phone-harness-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phone-harness-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phone-harness.com/
- group: docs
  title: ''
  type: Documentation
  url: https://phone-harness.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://phone-harness.com/docs/api-reference/sessions/get-session
- group: start
  title: ''
  type: GettingStarted
  url: https://phone-harness.com/docs/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/phone-harness
- group: start
  title: ''
  type: Login
  url: https://phone-harness.com/dashboard
- group: start
  title: ''
  type: SignUp
  url: https://phone-harness.com/cloud
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phone-harness.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phone-harness.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://phone-harness.com/#pricing
- group: operate
  title: ''
  type: Support
  url: mailto:support@phone-harness.com
- group: other
  title: ''
  type: Subprocessors
  url: https://phone-harness.com/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://phone-harness.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://phone-harness.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://phone-harness.com/privacy
created: '2026-12-23'
description: 'Phone Harness (Phone Harness Inc., Y Combinator) lets AI agents drive real phones: hosted Cloud Android emulators billed by the minute, dedicated Cloud iPhones on a flat subscription, or your own iPhone or Android. Its open-beta REST API starts and ends disposable phone sessions, exposes ADB access, snapshots and live viewers, and sends and receives iMessages with signed webhooks; a hosted MCP server and an MIT-licensed CLI give agents the same control.'
image: https://phone-harness.com/apple-touch-icon.png
json_schemas:
- name: Account
  property_count: 18
  slug: phone-harness-account
- name: HistoryItem
  property_count: 15
  slug: phone-harness-history-item
- name: IMessageStatus
  property_count: 12
  slug: phone-harness-imessage-status
- name: Inbound message
  property_count: 12
  slug: phone-harness-inbound-imessage
- name: Outbound message
  property_count: 12
  slug: phone-harness-outbound-imessage
- name: Session
  property_count: 23
  slug: phone-harness-session
jsonld:
- class_count: 32
  name: Phone Harness Context
  property_count: 121
  slug: phone-harness-context
layout: provider
mcp_servers:
- description: 'Official Phone Harness MCP server: gives an AI client tools to start a Cloud Android emulator or Cloud iPhone, read the screen, tap, type, swipe, open apps, send and read iMessages, and stop the phone'
  name: Phone Harness MCP server
  slug: phone-harness-mcp-server
modified: '2026-12-23'
name: Phone Harness
nav: Providers
network: true
overview: 'Phone Harness publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, ADB API, History API, and 5 more. Tagged areas include Company, Mobile Devices, Cloud Phones, Android, and I Phone.


  The Phone Harness catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Phone Harness'' developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, signup flow, and 36 more developer resources.'
plans:
- name: Phone Harness Plans Pricing
  plan_count: 4
  slug: phone-harness-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 7
  name: Phone Harness Rate Limits
  slug: phone-harness-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Phone Harness API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 9
  slug: phone-harness-rules
scopes:
- name: Phone Harness Scopes
  scope_count: 1
  slug: phone-harness-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 66.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.48
      facet: regulatory
      mean: 15.1
      score: 45.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.25
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 62.2
    discoverability: 68.3
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Phone Harness Authentication
  slug: phone-harness-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Phone Harness Domain Security
  slug: phone-harness-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: phone-harness-create-and-retrieve-session
  slug: phone-harness-create-and-retrieve-session
  url: https://artifacts.apis.io/phone-harness/skills/phone-harness-create-and-retrieve-session.md
- name: phone-harness-enable-adb-flow
  slug: phone-harness-enable-adb-flow
  url: https://artifacts.apis.io/phone-harness/skills/phone-harness-enable-adb-flow.md
- name: phone-harness-reset-phone
  slug: phone-harness-reset-phone
  url: https://artifacts.apis.io/phone-harness/skills/phone-harness-reset-phone.md
- name: phone-harness-send-imessage
  slug: phone-harness-send-imessage
  url: https://artifacts.apis.io/phone-harness/skills/phone-harness-send-imessage.md
slug: phone-harness
tags:
- Company
- Mobile Devices
- Cloud Phones
- Android
- I Phone
- I Message
- AI Agents
- Device Automation
- MCP
website: https://phone-harness.com/
---
