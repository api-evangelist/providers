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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: false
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
  score: 27.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hum API for creating sessions and managing internet service orders.
  name: Hum API
  slug: hum-api
- baseURL: https://api-sandbox.letshum.com
  baseurl_source: declared
  description: 'Hum API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Hum API
  slug: letshum-com-api
artifact_total: 11
asyncapis:
- description: ''
  name: Letshum Com Webhooks
  slug: letshum-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/letshum-com/rules/letshum-com-rules.yml
  title: ''
  type: Spectral
  url: rules/letshum-com-rules.yml
- group: design
  href: https://artifacts.apis.io/letshum-com/json-ld/letshum-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/letshum-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/letshum-com/vocabulary/letshum-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/letshum-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/letshum-com/asyncapi/letshum-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/letshum-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/letshum-com/data-model/letshum-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/letshum-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/letshum-com/changelog/letshum-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/letshum-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/letshum-com/conventions/letshum-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/letshum-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/letshum-com/conventions/letshum-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/letshum-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/letshum-com/authentication/letshum-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/letshum-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/letshum-com/conformance/letshum-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/letshum-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/letshum-com/llms/letshum-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/letshum-com-llms.txt
- group: other
  href: https://artifacts.apis.io/letshum-com/a2a/letshum-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/letshum-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/letshum-com/well-known/letshum-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/letshum-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/letshum-com/hosts/letshum-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/letshum-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/letshum-com/vendors/letshum-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/letshum-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.letshum.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/letshum
- group: auth
  href: https://artifacts.apis.io/letshum-com/security/letshum-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/letshum-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://letshum.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.letshum.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://letshum.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.letshum.com/api-integration
- group: start
  title: ''
  type: GettingStarted
  url: https://letshum.com/book-demo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://letshum.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://letshum.com/terms-of-service/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.letshum.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.letshum.com/.well-known/skills/index.json
coverage:
  checked: '2026-11-15'
  detail: Documentation is available as markdown but no OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.letshum.com/api-reference/sessions/create-new-session
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Hum provides an embeddable internet marketplace platform that lets resident‑focused apps search, compare, and order broadband services without leaving the app. By abstracting provider‑specific plans, pricing, and activation flows, Hum enables white‑label, provider‑neutral integrations that generate revenue for app owners through commissions on activations.
image: https://letshum.com/og-default.png
json_schemas:
- name: DeleteSessionsTokenResponse
  property_count: 2
  slug: letshum-com-delete-sessions-token-response
- name: GetAnalyticsSessionsIdResponse
  property_count: 1
  slug: letshum-com-get-analytics-sessions-id-response
- name: GetPingResponse
  property_count: 2
  slug: letshum-com-get-ping-response
- name: GetSessionsTokenServicesInternetResponse
  property_count: 3
  slug: letshum-com-get-sessions-token-services-internet-response
jsonld:
- class_count: 4
  name: Letshum Com Context
  property_count: 6
  slug: letshum-com-context
layout: provider
modified: '2026-11-15'
name: Hum
nav: Providers
network: true
overview: 'Hum is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Internet, Marketplace, White Label, Real Estate, and Software-as-a-Service.


  The Hum catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Hum''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, and 22 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Hum API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: letshum-com-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 36.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.05
  coverage:
    artifact_dirs: 23
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 29.7
    developer_ergonomics: 55.1
    discoverability: 64.3
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/letshum-com/letshum-com-2026-12-08T224443.png
security:
- kind: authentication
  name: Hum Authentication
  slug: letshum-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Hum Domain Security
  slug: letshum-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: letshum-com
tags:
- Internet
- Marketplace
- White Label
- Real Estate
- Software-as-a-Service
website: https://letshum.com/
---
