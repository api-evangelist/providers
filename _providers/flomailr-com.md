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
    event_surface_described: false
    idempotency: derived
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'flomailr API as documented publicly: 31 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: flomailr API
  slug: flomailr-com-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/flomailr-com/rules/flomailr-com-rules.yml
  title: ''
  type: Spectral
  url: rules/flomailr-com-rules.yml
- group: design
  href: https://artifacts.apis.io/flomailr-com/json-ld/flomailr-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flomailr-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/flomailr-com/vocabulary/flomailr-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flomailr-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flomailr-com/data-model/flomailr-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flomailr-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/flomailr-com/conventions/flomailr-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flomailr-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/flomailr-com/conventions/flomailr-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flomailr-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/flomailr-com/authentication/flomailr-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flomailr-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/flomailr-com/conformance/flomailr-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flomailr-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flomailr-com/llms/flomailr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flomailr-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/flomailr-com/well-known/flomailr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flomailr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/flomailr-com/hosts/flomailr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flomailr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flomailr-com/vendors/flomailr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flomailr-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flomailr.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flomailr.com/privacy
- group: start
  title: ''
  type: Login
  url: https://flomailr.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://flomailr.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://flomailr.com/docs/quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://flomailr.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/flomailr-com/security/flomailr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flomailr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flomailr.com/
created: '2026-11-08'
description: Flomailr provides AI‑powered email design, allowing users to chat with Claude or other AI models to generate on‑brand email content. The service offers a preview chat interface, server‑side guardrails, and free usage for up to 500 contacts. It aims to simplify email creation by turning plain‑language requests into professional messages, integrating AI assistance directly into the email workflow.
json_schemas:
- name: GetApiV1EventsResponse
  property_count: 8
  slug: flomailr-com-get-api-v1-events-response
- name: GetApiV1KeysIdResponse
  property_count: 6
  slug: flomailr-com-get-api-v1-keys-id-response
- name: GetApiV1KeysResponse
  property_count: 6
  slug: flomailr-com-get-api-v1-keys-response
- name: GetApiV1ListsIdResponse
  property_count: 5
  slug: flomailr-com-get-api-v1-lists-id-response
- name: PatchApiV1FormsIdRequest
  property_count: 5
  slug: flomailr-com-patch-api-v1-forms-id-request
- name: PostApiV1EventsRequest
  property_count: 8
  slug: flomailr-com-post-api-v1-events-request
jsonld:
- class_count: 29
  name: Flomailr Com Context
  property_count: 37
  slug: flomailr-com-context
layout: provider
modified: '2026-11-08'
name: flomailr
nav: Providers
network: true
overview: 'flomailr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Email, Design, and Chatbots.


  The flomailr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  flomailr''s developer surface includes authentication, engineering blog, getting-started guide, API reference, and 16 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: flomailr API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: flomailr-com-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    base: 27.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.86
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 32.6
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.9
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flomailr-com/flomailr-com-2026-12-08T210001.png
security:
- kind: authentication
  name: flomailr Authentication
  slug: flomailr-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: flomailr Domain Security
  slug: flomailr-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flomailr-com
tags:
- Company
- Artificial Intelligence
- Email
- Design
- Chatbots
- Marketing
website: https://flomailr.com/
---
