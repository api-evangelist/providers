---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: API reference for Minded's AI employee platform
  name: Minded API
  slug: minded-api
- baseURL: https://app.minded.com
  baseurl_source: declared
  description: Minded API reference API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Minded API reference API
  slug: api-reference-api
- baseURL: https://app.minded.com
  baseurl_source: declared
  description: Minded core API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Minded core API
  slug: core-api
- baseURL: https://app.minded.com
  baseurl_source: declared
  description: Minded Developers API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Minded Developers API
  slug: developers-api
artifact_total: 23
asyncapis:
- description: ''
  name: Minded Webhooks
  slug: minded-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/minded/plans/minded-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/minded-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/minded/rules/minded-rules.yml
  title: ''
  type: Spectral
  url: rules/minded-rules.yml
- group: design
  href: https://artifacts.apis.io/minded/json-ld/minded-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/minded-context.jsonld
- group: design
  href: https://artifacts.apis.io/minded/vocabulary/minded-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/minded-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/minded/asyncapi/minded-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/minded-webhooks.yml
- group: design
  href: https://artifacts.apis.io/minded/data-model/minded-data-model.yml
  title: ''
  type: DataModel
  url: data-model/minded-data-model.yml
- group: operate
  href: https://artifacts.apis.io/minded/changelog/minded-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/minded-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.minded.com/security
- group: auth
  href: https://artifacts.apis.io/minded/authentication/minded-authentication.yml
  title: ''
  type: Authentication
  url: authentication/minded-authentication.yml
- group: operate
  href: https://artifacts.apis.io/minded/lifecycle/minded-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/minded-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/minded/lifecycle/minded-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/minded-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/minded/conformance/minded-conformance.yml
  title: ''
  type: Conformance
  url: conformance/minded-conformance.yml
- group: agent
  href: https://artifacts.apis.io/minded/llms/minded-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minded-llms.txt
- group: agent
  href: https://artifacts.apis.io/minded/well-known/minded-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/minded-well-known.yml
- group: other
  href: https://artifacts.apis.io/minded/hosts/minded-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/minded-hosts.yml
- group: other
  href: https://artifacts.apis.io/minded/vendors/minded-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/minded-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.minded.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.minded.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.minded.com/
- group: auth
  title: ''
  type: Security
  url: https://www.minded.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.minded.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.minded.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.minded.com/docs/developers/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://www.minded.com/docs/api-reference/chats.send
- group: start
  title: ''
  type: GettingStarted
  url: https://www.minded.com/docs/developers/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.minded.com/
- group: auth
  href: https://artifacts.apis.io/minded/security/minded-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/minded-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/minded/security/minded-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/minded-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/minded/security/minded-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minded-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.minded.com/
coverage:
  checked: '2026-12-22'
  detail: Documentation lists API endpoints but no machine‑readable OpenAPI, GraphQL or AsyncAPI spec is available.
  evidence:
  - status: 404
    url: https://api.minded.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Minded provides an AI employee platform that automates work across an organization. The service integrates with existing tools, offers AI‑driven agents for roles such as sales, finance, and support, and promises significant time and cost savings. Backed by Y‑Combinator, Minded showcases product demos, pricing, and documentation on its site, highlighting use cases from companies like eToro and American Express.
image: https://www.minded.com/assets/og-halo.jpg?v=2
json_schemas:
- name: GetUsageResponse
  property_count: 6
  slug: minded-get-usage-response
- name: GetV1AgentsRunsStringFilesResponse
  property_count: 1
  slug: minded-get-v1-agents-runs-string-files-response
- name: GetV1AgentsRunsStringStreamResponse
  property_count: 4
  slug: minded-get-v1-agents-runs-string-stream-response
- name: GetV1ChatsStringFramesResponse
  property_count: 52
  slug: minded-get-v1-chats-string-frames-response
- name: GetV1ChatsStringStreamResponse
  property_count: 52
  slug: minded-get-v1-chats-string-stream-response
- name: GetV1ChatsStringWakeUpsResponse
  property_count: 1
  slug: minded-get-v1-chats-string-wake-ups-response
- name: GetV1UsageResponse
  property_count: 7
  slug: minded-get-v1-usage-response
- name: PostActionsNameResponse
  property_count: 3
  slug: minded-post-actions-name-response
- name: PostAgentsAgentRunsResponse
  property_count: 3
  slug: minded-post-agents-agent-runs-response
- name: PostV1ChatsRequest
  property_count: 2
  slug: minded-post-v1-chats-request
- name: PostV1ChatsResponse
  property_count: 5
  slug: minded-post-v1-chats-response
jsonld:
- class_count: 31
  name: Minded Context
  property_count: 89
  slug: minded-context
layout: provider
modified: '2026-12-21'
name: Minded
nav: Providers
network: true
overview: 'Minded is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including API reference API, core API, Developers API, and 1 more. Tagged areas include Company, Artificial Intelligence, Automation, Software-as-a-Service, and Enterprise.


  The Minded catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Minded''s developer surface includes changelog, authentication, support, pricing, API reference, getting-started guide, documentation, and 23 more developer resources.'
plans:
- name: Minded Plans Pricing
  plan_count: 3
  slug: minded-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Minded API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: minded-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    base: 47.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.98
  coverage:
    artifact_dirs: 22
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 33.3
    developer_ergonomics: 44.2
    discoverability: 69.6
    operational_transparency: 52.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Minded Authentication
  slug: minded-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Minded Domain Security
  slug: minded-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Minded Vulnerability Disclosure
  slug: minded-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Minded Trust Center
  slug: minded-trust-center
  summary_line: SOC 2, GDPR
slug: minded
tags:
- Company
- Artificial Intelligence
- Automation
- Software-as-a-Service
- Enterprise
- Productivity
website: https://www.minded.com/
---
