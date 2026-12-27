---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
  score: 41.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.frigade.com
  baseurl_source: declared
  description: Frigade API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Frigade API
  slug: frigade-api
artifact_total: 12
asyncapis:
- description: ''
  name: Frigade Webhooks
  slug: frigade-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/frigade/plans/frigade-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frigade-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/frigade/rules/frigade-rules.yml
  title: ''
  type: Spectral
  url: rules/frigade-rules.yml
- group: design
  href: https://artifacts.apis.io/frigade/json-ld/frigade-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/frigade-context.jsonld
- group: design
  href: https://artifacts.apis.io/frigade/vocabulary/frigade-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frigade-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/frigade/asyncapi/frigade-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/frigade-webhooks.yml
- group: design
  href: https://artifacts.apis.io/frigade/data-model/frigade-data-model.yml
  title: ''
  type: DataModel
  url: data-model/frigade-data-model.yml
- group: design
  href: https://artifacts.apis.io/frigade/conformance/frigade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frigade-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frigade/llms/frigade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frigade-llms.txt
- group: other
  href: https://artifacts.apis.io/frigade/a2a/frigade-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/frigade-a2a.yml
- group: agent
  href: https://artifacts.apis.io/frigade/well-known/frigade-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frigade-well-known.yml
- group: other
  href: https://artifacts.apis.io/frigade/hosts/frigade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frigade-hosts.yml
- group: other
  href: https://artifacts.apis.io/frigade/vendors/frigade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frigade-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frigade.com/legal/assistant/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://frigade.com/security
- group: build
  title: ''
  type: SDKs
  url: https://engage-docs.frigade.com/sdk/overview
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frigade.com/legal/assistant/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://frigade.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.frigade.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FrigadeHQ
- group: start
  title: ''
  type: DeveloperPortal
  url: https://frigade.com/features/developer
- group: company
  title: ''
  type: Blog
  url: https://frigade.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://engage-docs.frigade.com/api-reference/authorization
- group: start
  title: ''
  type: GettingStarted
  url: https://engage-docs.frigade.com/quickstart
- group: auth
  href: https://artifacts.apis.io/frigade/security/frigade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frigade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frigade.com
- group: docs
  title: ''
  type: Documentation
  url: https://engage-docs.frigade.com
coverage:
  checked: '2026-12-16'
  detail: Provider docs are rendered via JavaScript and no machine‑readable OpenAPI spec is publicly accessible.
  evidence:
  - status: 200
    url: https://engage-docs.frigade.com/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Frigade is an AI‑native digital adoption platform that helps product teams guide users through onboarding, feature adoption, and support interactions. By embedding an intelligent assistant directly into web and mobile apps, Frigade delivers contextual tours, AI‑generated suggestions, and real‑time help without requiring code changes. The platform supports customizable flows, analytics on user engagement, and integrates with existing tooling to improve activation, retention, and expansion.
image: https://frigade.com/opengraph-image.png
json_schemas:
- name: GetV1FlowsNumericflowidResponse
  property_count: 11
  slug: frigade-get-v1-flows-numericflowid-response
- name: GetV1GroupsResponse
  property_count: 2
  slug: frigade-get-v1-groups-response
- name: GetV1PublicFlowsSlugResponse
  property_count: 2
  slug: frigade-get-v1-public-flows-slug-response
- name: GetV1UsersResponse
  property_count: 2
  slug: frigade-get-v1-users-response
- name: PostV1PublicGroupsResponse
  property_count: 2
  slug: frigade-post-v1-public-groups-response
- name: PostV1PublicUsersResponse
  property_count: 2
  slug: frigade-post-v1-public-users-response
jsonld:
- class_count: 6
  name: Frigade Context
  property_count: 15
  slug: frigade-context
layout: provider
modified: '2026-12-16'
name: Frigade
nav: Providers
network: true
overview: 'Frigade is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Digital Adoption, Onboarding, and Product Analytics.


  The Frigade catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Frigade''s developer surface includes pricing, engineering blog, API reference, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: Frigade Plans Pricing
  plan_count: 2
  slug: frigade-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Frigade API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: frigade-rules
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 41.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.58
  coverage:
    artifact_dirs: 18
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 42.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Frigade Domain Security
  slug: frigade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: frigade
tags:
- Company
- Artificial Intelligence
- Digital Adoption
- Onboarding
- Product Analytics
website: https://frigade.com
---
