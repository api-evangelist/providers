---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Finic Agentic Access
  operation_count: 72
  slug: finic-agentic-access
  summary_line: 72 operations · 41 acting
api_count: 1
apis:
- baseURL: https://api.finic.ai
  baseurl_source: declared
  description: The Ask API from Finic, for ask.
  name: Finic Ask API
  slug: finic-ask-api
- baseURL: https://api.finic.ai
  baseurl_source: declared
  description: The Business records API from Finic, for business records.
  name: Finic Business records API
  slug: finic-business-records-api
- baseURL: https://api.finic.ai
  baseurl_source: declared
  description: The Businesses API from Finic, for businesses.
  name: Finic Businesses API
  slug: finic-businesses-api
- baseURL: https://api.finic.ai
  baseurl_source: declared
  description: The Calibrate API from Finic, for calibrate.
  name: Finic Calibrate API
  slug: finic-calibrate-api
- baseURL: https://api.finic.ai
  baseurl_source: declared
  description: The Events API from Finic, for events.
  name: Finic Events API
  slug: finic-events-api
- baseURL: https://api.finic.ai
  baseurl_source: declared
  description: The Identify API from Finic, for identify.
  name: Finic Identify API
  slug: finic-identify-api
- baseURL: https://api.finic.ai
  baseurl_source: declared
  description: The Jobs API from Finic, for jobs.
  name: Finic Jobs API
  slug: finic-jobs-api
- baseURL: https://api.finic.ai
  baseurl_source: declared
  description: The Score API from Finic, for score.
  name: Finic Score API
  slug: finic-score-api
- baseURL: https://api.finic.ai
  baseurl_source: declared
  description: The Screenings API from Finic, for screenings.
  name: Finic Screenings API
  slug: finic-screenings-api
- baseURL: https://api.finic.ai
  baseurl_source: declared
  description: The Verifications API from Finic, for verifications.
  name: Finic Verifications API
  slug: finic-verifications-api
- baseURL: https://api.finic.ai
  baseurl_source: declared
  description: The Webhooks API from Finic, for webhooks.
  name: Finic Webhooks API
  slug: finic-webhooks-api
artifact_total: 26
asyncapis:
- description: ''
  name: Finic Webhooks
  slug: finic-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/finic/agentic-access/finic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finic-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/finic/plans/finic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finic-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/finic/rules/finic-rules.yml
  title: ''
  type: Spectral
  url: rules/finic-rules.yml
- group: design
  href: https://artifacts.apis.io/finic/json-ld/finic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finic-context.jsonld
- group: design
  href: https://artifacts.apis.io/finic/vocabulary/finic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finic-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/finic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finic/asyncapi/finic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/finic-webhooks.yml
- group: design
  href: https://artifacts.apis.io/finic/data-model/finic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finic-data-model.yml
- group: auth
  href: https://artifacts.apis.io/finic/authentication/finic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finic-authentication.yml
- group: design
  href: https://artifacts.apis.io/finic/errors/finic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finic/conformance/finic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finic/llms/finic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finic-llms.txt
- group: agent
  href: https://artifacts.apis.io/finic/well-known/finic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finic-well-known.yml
- group: other
  href: https://artifacts.apis.io/finic/hosts/finic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finic-hosts.yml
- group: other
  href: https://artifacts.apis.io/finic/vendors/finic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finic-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finic.ai/policies/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.finic.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.finic.ai/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.finic.ai`
- group: docs
  title: ''
  type: APIReference
  url: https://docs.finic.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/finic/security/finic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finic.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.finic.ai
- group: company
  title: ''
  type: Blog
  url: https://finic.ai/blog
- group: other
  title: ''
  type: Policies
  url: https://finic.ai/policies
- group: operate
  title: ''
  type: Support
  url: https://app.finic.ai/login
created: '2026-12-16'
description: Finic provides frontier AI-powered real‑time decisioning to stop fraud, abuse, and financial crimes. Using its proprietary Question‑Bottleneck Scoring technique, Finic delivers human‑level judgment in milliseconds at a fraction of a cent per decision. The platform offers risk scores, explainable answers, continuous monitoring, and easy integration for developers, helping businesses detect and prevent malicious activity efficiently.
image: https://finic.ai/images/og-image.png
json_schemas:
- name: IdentifyEntity
  property_count: 18
  slug: finic-identify-entity
- name: IdentifyEvent
  property_count: 16
  slug: finic-identify-event
- name: IdentifyLookupResponse
  property_count: 16
  slug: finic-identify-lookup-response
- name: IdentifySession
  property_count: 45
  slug: finic-identify-session
- name: ScoringModelDetail
  property_count: 10
  slug: finic-scoring-model-detail
- name: ScoringModel
  property_count: 9
  slug: finic-scoring-model
jsonld:
- class_count: 45
  name: Finic Context
  property_count: 194
  slug: finic-context
layout: provider
modified: '2026-12-16'
name: Finic
nav: Providers
network: true
overview: 'Finic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Ask API, Business records API, Businesses API, and 8 more. Tagged areas include Company, Artificial Intelligence, Fraud Prevention, Real-Time, and Decisioning.


  The Finic catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Finic''s developer surface includes authentication, pricing, getting-started guide, API reference, documentation, engineering blog, support, and 19 more developer resources.'
plans:
- name: Finic Plans Pricing
  plan_count: 4
  slug: finic-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Finic API Rules
  rule_count: 51
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 7
  slug: finic-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 15.1
      score: 15.5
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 51.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.58
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 77.8
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 7.1
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Finic Authentication
  slug: finic-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Finic Domain Security
  slug: finic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: finic-create-and-test-webhook
  slug: finic-create-and-test-webhook
  url: https://artifacts.apis.io/finic/skills/finic-create-and-test-webhook.md
- name: finic-manage-business-record
  slug: finic-manage-business-record
  url: https://artifacts.apis.io/finic/skills/finic-manage-business-record.md
slug: finic
tags:
- Company
- Artificial Intelligence
- Fraud Prevention
- Real-Time
- Decisioning
website: https://finic.ai
---
