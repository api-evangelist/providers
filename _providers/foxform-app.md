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
    agent_skills: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: FoxForm Agentic Access
  operation_count: 23
  slug: foxform-app-agentic-access
  summary_line: 23 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.foxform.app
  baseurl_source: declared
  description: Aggregated per-question statistics and CSV export.
  name: FoxForm Analytics API
  slug: foxform-app-analytics-api
- baseURL: https://api.foxform.app
  baseurl_source: declared
  description: Create, read, update, delete, clone, publish and AI-generate forms/funnels.
  name: FoxForm Forms API
  slug: foxform-app-forms-api
- baseURL: https://api.foxform.app
  baseurl_source: declared
  description: Manage account-level Connect destinations (tracking pixels, webhooks, Zapier/Make, Slack, Google Sheets) and link them to forms.
  name: FoxForm Integrations API
  slug: foxform-app-integrations-api
- baseURL: https://api.foxform.app
  baseurl_source: declared
  description: Read form responses and aggregated analytics. Collection is beacon-driven.
  name: FoxForm Responses API
  slug: foxform-app-responses-api
- baseURL: https://api.foxform.app
  baseurl_source: declared
  description: Authenticated user profile and asset uploads.
  name: FoxForm Users API
  slug: foxform-app-users-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/foxform-app/agentic-access/foxform-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/foxform-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/foxform-app/rules/foxform-app-rules.yml
  title: ''
  type: Spectral
  url: rules/foxform-app-rules.yml
- group: design
  href: https://artifacts.apis.io/foxform-app/json-ld/foxform-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/foxform-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/foxform-app/vocabulary/foxform-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foxform-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/foxform-app/data-model/foxform-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/foxform-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/foxform-app/errors/foxform-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/foxform-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/foxform-app/conformance/foxform-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foxform-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foxform-app/llms/foxform-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foxform-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/foxform-app/well-known/foxform-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foxform-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/foxform-app/hosts/foxform-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foxform-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/foxform-app/vendors/foxform-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foxform-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://dashboard.foxform.app/login
- group: docs
  title: ''
  type: APIReference
  url: https://foxform.app/docs.html
- group: auth
  href: https://artifacts.apis.io/foxform-app/authentication/foxform-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/foxform-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/foxform-app/security/foxform-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foxform-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foxform.app/
- group: docs
  title: ''
  type: Documentation
  url: https://foxform.app/docs
- group: operate
  title: ''
  type: Support
  url: https://foxform.app/support
- group: company
  title: ''
  type: Blog
  url: https://foxform.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foxform.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foxform.app/privacy
created: '2026-11-08'
description: FoxForm is a form, quiz and survey builder platform that enables users to create interactive forms with AI‑driven scoring and branching. It offers a visual builder, customizable templates, real‑time analytics, and integration options for embedding forms on websites or sharing via links. The service targets businesses and developers looking to collect structured data, qualify leads, or deliver personalized experiences through dynamic questionnaires.
image: https://foxform.app/og-image.jpg
json_schemas:
- name: CreateIntegrationRequest
  property_count: 3
  slug: foxform-app-create-integration-request
- name: FormInput
  property_count: 12
  slug: foxform-app-form-input
- name: GetAggregatedStatsResponse
  property_count: 3
  slug: foxform-app-get-aggregated-stats-response
- name: GetUserProfileResponse
  property_count: 2
  slug: foxform-app-get-user-profile-response
- name: IntegrationUsageResponse
  property_count: 2
  slug: foxform-app-integration-usage-response
- name: ListFormsResponse
  property_count: 5
  slug: foxform-app-list-forms-response
- name: ListResponsesResponse
  property_count: 5
  slug: foxform-app-list-responses-response
- name: PublishFormResponse
  property_count: 6
  slug: foxform-app-publish-form-response
jsonld:
- class_count: 57
  name: Foxform App Context
  property_count: 237
  slug: foxform-app-context
layout: provider
modified: '2026-11-08'
name: FoxForm
nav: Providers
network: true
overview: 'FoxForm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Analytics API, Forms API, Integrations API, and 2 more. Tagged areas include Company, Form Builder, Surveys, Quiz, and Artificial Intelligence.


  The FoxForm catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FoxForm''s developer surface includes API reference, authentication, documentation, support, engineering blog, and 16 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: FoxForm API Rules
  rule_count: 56
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 5
  slug: foxform-app-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.76
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 37.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/foxform-app/foxform-app-2026-12-08T210701.png
security:
- kind: authentication
  name: FoxForm Authentication
  slug: foxform-app-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: FoxForm Domain Security
  slug: foxform-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: foxform-app
tags:
- Company
- Form Builder
- Surveys
- Quiz
- Artificial Intelligence
website: https://foxform.app/
---
