---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    pagination_ratio: na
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
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Inbox Academy Agentic Access
  operation_count: 3
  slug: inboxacademy-io-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://inboxacademy.io/learning/api/v1/
  baseurl_source: declared
  description: The Learning API from Inbox Academy — 3 operation(s) for learning.
  name: Inbox Academy Learning API
  slug: inboxacademy-io-learning-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/inboxacademy-io/agentic-access/inboxacademy-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inboxacademy-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/inboxacademy-io/rules/inboxacademy-io-rules.yml
  title: ''
  type: Spectral
  url: rules/inboxacademy-io-rules.yml
- group: design
  href: https://artifacts.apis.io/inboxacademy-io/json-ld/inboxacademy-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inboxacademy-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/inboxacademy-io/vocabulary/inboxacademy-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inboxacademy-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inboxacademy-io/data-model/inboxacademy-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inboxacademy-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/inboxacademy-io/authentication/inboxacademy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inboxacademy-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/inboxacademy-io/errors/inboxacademy-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inboxacademy-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inboxacademy-io/conformance/inboxacademy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inboxacademy-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inboxacademy-io/llms/inboxacademy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inboxacademy-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/inboxacademy-io/well-known/inboxacademy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inboxacademy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/inboxacademy-io/hosts/inboxacademy-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inboxacademy-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/inboxacademy-io/vendors/inboxacademy-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inboxacademy-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inboxacademy.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inboxacademy.io/privacy
- group: start
  title: ''
  type: Login
  url: https://inboxacademy.io/accounts/login/
- group: docs
  title: ''
  type: Documentation
  url: https://inboxacademy.io/docs/api
- group: company
  title: ''
  type: Blog
  url: https://inboxacademy.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://inboxacademy.io/solutions/employee-onboarding/
- group: docs
  title: ''
  type: APIReference
  url: https://inboxacademy.io/docs/api/
- group: auth
  href: https://artifacts.apis.io/inboxacademy-io/security/inboxacademy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inboxacademy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inboxacademy.io/
created: '2026-11-12'
description: Inbox Academy is an email‑course platform that lets organizations create, schedule and deliver onboarding, training, and educational content directly to learners’ inboxes. It supports multi‑track courses, AI‑assisted content creation, verifiable certificates, and integrates with tools like Zapier and the public API for automated enrollment. The service offers a 14‑day free trial and various pricing plans without requiring a credit card to start.
image: https://inboxacademy.io/static/images/og-home.c909f1dec2ad.png
json_schemas:
- name: AlreadyEnrolledResponse
  property_count: 1
  slug: inboxacademy-io-already-enrolled-response
- name: EnrollmentCreateRequest
  property_count: 4
  slug: inboxacademy-io-enrollment-create-request
- name: EnrollmentCreatedResponse
  property_count: 2
  slug: inboxacademy-io-enrollment-created-response
- name: GateUnlockRequest
  property_count: 1
  slug: inboxacademy-io-gate-unlock-request
- name: GateUnlockResponse
  property_count: 3
  slug: inboxacademy-io-gate-unlock-response
- name: PingResponse
  property_count: 1
  slug: inboxacademy-io-ping-response
jsonld:
- class_count: 9
  name: Inboxacademy Io Context
  property_count: 13
  slug: inboxacademy-io-context
layout: provider
modified: '2026-11-12'
name: Inbox Academy
nav: Providers
network: true
overview: 'Inbox Academy publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Learning API. Tagged areas include Email, Onboarding, Training, Education, and Software-as-a-Service.


  The Inbox Academy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inbox Academy''s developer surface includes authentication, documentation, engineering blog, getting-started guide, API reference, and 16 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Inbox Academy API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: inboxacademy-io-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 18.4
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.14
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 67.7
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Inbox Academy Authentication
  slug: inboxacademy-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Inbox Academy Domain Security
  slug: inboxacademy-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: inboxacademy-io
tags:
- Email
- Onboarding
- Training
- Education
- Software-as-a-Service
- Platform
website: https://inboxacademy.io/
---
