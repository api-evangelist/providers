---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Intelligent OCR API with multiple engines and smart routing
  name: SCRIBETOOLS Api API
  slug: scribetools-api-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/scribetools-com/plans/scribetools-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scribetools-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scribetools-com/rules/scribetools-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scribetools-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scribetools-com/json-ld/scribetools-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scribetools-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scribetools-com/vocabulary/scribetools-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scribetools-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scribetools-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scribetools-com/data-model/scribetools-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scribetools-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/scribetools-com/conventions/scribetools-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scribetools-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/scribetools-com/conventions/scribetools-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scribetools-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/scribetools-com/errors/scribetools-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scribetools-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scribetools-com/conformance/scribetools-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scribetools-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scribetools-com/well-known/scribetools-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scribetools-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scribetools-com/hosts/scribetools-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scribetools-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scribetools-com/vendors/scribetools-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scribetools-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scribetools-com/security/scribetools-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scribetools-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scribetools.com/
- group: company
  title: ''
  type: Blog
  url: https://scribetools.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://scribetools.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scribetools.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scribetools.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://scribetools.com/contact
created: '2026-11-24'
description: ScribeTools provides AI‑powered document processing services that turn long, messy scans of books, archives, contracts and official records into clean, editable text. Built Arabic‑first and supporting many languages, the platform offers features like OCR, translation, table extraction, and PDF searchable conversion, delivering hundreds of pages at a time with a free tier of 50 credits.
image: https://scribetools.com/images/og-home-en.png
json_schemas:
- name: Body_create_sync_jobs_api_v1_sync_jobs_post
  property_count: 12
  slug: scribetools-com-body-create-sync-jobs-api-v1-sync-jobs-post
- name: CreateJobRequest
  property_count: 7
  slug: scribetools-com-create-job-request
- name: CreateOutcomeJobRequest
  property_count: 10
  slug: scribetools-com-create-outcome-job-request
- name: OutcomeJobCreated
  property_count: 8
  slug: scribetools-com-outcome-job-created
- name: OutcomeJobStatus
  property_count: 15
  slug: scribetools-com-outcome-job-status
- name: UploadUrlsRequest
  property_count: 5
  slug: scribetools-com-upload-urls-request
jsonld:
- class_count: 83
  name: Scribetools Com Context
  property_count: 183
  slug: scribetools-com-context
layout: provider
modified: '2026-11-24'
name: ScribeTools
nav: Providers
network: true
overview: 'ScribeTools publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Api API. Tagged areas include Artificial Intelligence, Document Processing, OCR, Translation, and Arabic.


  The ScribeTools catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ScribeTools'' developer surface includes engineering blog, pricing, support, and 17 more developer resources.'
plans:
- name: ScribeTools Plans Pricing
  plan_count: 6
  slug: scribetools-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: ScribeTools API Rules
  rule_count: 39
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 8
  slug: scribetools-com-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 36.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.05
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 13.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
  provenance:
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: domain-security
  name: ScribeTools Domain Security
  slug: scribetools-com-domain-security
  summary_line: TLSv1.3
slug: scribetools-com
tags:
- Artificial Intelligence
- Document Processing
- OCR
- Translation
- Arabic
website: https://scribetools.com/
---
