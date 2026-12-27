---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: BotCity provides a platform for automating desktop and web applications via Python and AI. Documentation is at https://documentation.botcity.dev/.
  name: BotCity API
  slug: botcity-api-2
- baseURL: https://your-company.botcity.dev
  baseurl_source: declared
  description: BotCity API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: BotCity API
  slug: botcity-api
artifact_total: 13
asyncapis:
- description: ''
  name: Botcity Webhooks
  slug: botcity-webhooks
common:
- group: design
  href: https://artifacts.apis.io/botcity/rules/botcity-rules.yml
  title: ''
  type: Spectral
  url: rules/botcity-rules.yml
- group: design
  href: https://artifacts.apis.io/botcity/json-ld/botcity-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/botcity-context.jsonld
- group: design
  href: https://artifacts.apis.io/botcity/vocabulary/botcity-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/botcity-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/botcity/asyncapi/botcity-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/botcity-webhooks.yml
- group: design
  href: https://artifacts.apis.io/botcity/data-model/botcity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/botcity-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://botcity.dev/security
- group: design
  href: https://artifacts.apis.io/botcity/conformance/botcity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/botcity-conformance.yml
- group: agent
  href: https://artifacts.apis.io/botcity/llms/botcity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/botcity-llms.txt
- group: other
  href: https://artifacts.apis.io/botcity/hosts/botcity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/botcity-hosts.yml
- group: other
  href: https://artifacts.apis.io/botcity/vendors/botcity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/botcity-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://botcity.dev/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.botcity.dev/portal/en/home
- group: auth
  title: ''
  type: Security
  url: https://botcity.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://botcity.dev/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.botcity.dev/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/botcity-dev
- group: company
  title: ''
  type: Blog
  url: https://blog.botcity.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.botcity.dev/getting-started/botcity-studio-sdk/index
- group: docs
  title: ''
  type: Documentation
  url: https://developers.botcity.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.botcity.dev`
- group: auth
  href: https://artifacts.apis.io/botcity/security/botcity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/botcity-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/botcity/security/botcity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/botcity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/botcity/security/botcity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/botcity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://botcity.dev
created: '2026-12-11'
description: BotCity provides a platform for automating desktop and web applications using Python and AI. Their solution enables developers and enterprises to build bots that interact with graphical user interfaces, integrate with APIs, and orchestrate workflows without needing low‑level code. BotCity focuses on simplifying RPA (Robotic Process Automation) and AI governance, offering tools for testing, deployment, and monitoring of automation scripts across Windows, macOS, and Linux environments. The company is backed by Y‑Combinator and aims to accelerate digital transformation through accessible automation technology.
image: https://cdn.prod.website-files.com/6487203eebdb29c0fff6af27/6a7cfc873fe57839316e0c98_WhatsApp%20Image%202026-08-12%20at%2023.12.52.jpeg
json_schemas:
- name: GetApiV1InsightsAutomationResponse
  property_count: 11
  slug: botcity-get-api-v1-insights-automation-response
- name: GetApiV1InsightsRunnersResponse
  property_count: 12
  slug: botcity-get-api-v1-insights-runners-response
- name: GetApiV1InsightsTasksResponse
  property_count: 11
  slug: botcity-get-api-v1-insights-tasks-response
- name: PostApiV2WorkspaceLoginRequest
  property_count: 2
  slug: botcity-post-api-v2-workspace-login-request
- name: PostApiV2WorkspaceLoginResponse
  property_count: 2
  slug: botcity-post-api-v2-workspace-login-response
jsonld:
- class_count: 5
  name: Botcity Context
  property_count: 27
  slug: botcity-context
layout: provider
modified: '2026-12-11'
name: BotCity
nav: Providers
network: true
overview: 'BotCity is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Python, AI Governance, Automation, Citizen Developers, and Orchestrator.


  The BotCity catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BotCity''s developer surface includes support, engineering blog, getting-started guide, documentation, and 20 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: BotCity API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: botcity-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 33.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.72
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 32.2
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 35.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BotCity Domain Security
  slug: botcity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BotCity Vulnerability Disclosure
  slug: botcity-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: BotCity Trust Center
  slug: botcity-trust-center
  summary_line: SOC 2, ISO 27001
slug: botcity
tags:
- Python
- AI Governance
- Automation
- Citizen Developers
- Orchestrator
- Developer Tools
- Insights
website: https://botcity.dev
---
