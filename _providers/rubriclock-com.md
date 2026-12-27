---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Detect AI‑generated text using the Veyra model (v3.2).
  name: Veyra AI-text detection API
  slug: veyra-ai-text-detection-api
- baseURL: https://rubriclock.com
  baseurl_source: declared
  description: RubricLock - Veyra API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: RubricLock - Veyra API
  slug: rubriclock-com-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/rubriclock-com/rate-limits/rubriclock-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rubriclock-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rubriclock-com/plans/rubriclock-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rubriclock-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rubriclock-com/rules/rubriclock-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rubriclock-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rubriclock-com/json-ld/rubriclock-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rubriclock-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rubriclock-com/vocabulary/rubriclock-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rubriclock-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rubriclock-com/data-model/rubriclock-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rubriclock-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/rubriclock-com/authentication/rubriclock-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rubriclock-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/rubriclock-com/conformance/rubriclock-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rubriclock-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/rubriclock-com/hosts/rubriclock-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rubriclock-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rubriclock-com/vendors/rubriclock-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rubriclock-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rubriclock.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://rubriclock.com/developers/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://rubriclock.com/developers/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/rubriclock-com/security/rubriclock-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rubriclock-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rubriclock.com
- group: docs
  title: ''
  type: Documentation
  url: https://rubriclock.com/developers/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://rubriclock.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rubriclock.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rubriclock.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://rubriclock.com/support
coverage:
  checked: '2026-12-21'
  detail: Documentation provides usage examples but no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://rubriclock.com/developers/docs/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: RubricLock offers the Veyra AI‑text detection service, a proprietary model (version 3.2) that analyses English passages to identify signs of AI generation, editing, and humanisation. The platform provides tools for educators, students, and developers to detect AI‑generated content in assignments, exams, and academic work. Users can obtain free API credits each month and access extensive research documentation, model details, pricing plans, and support resources directly from the RubricLock website.
image: https://rubriclock.com/rubriclock-mark-transparent.png
json_schemas:
- name: PostApiVeyraV1ClassifyRequest
  property_count: 2
  slug: rubriclock-com-post-api-veyra-v1-classify-request
jsonld:
- class_count: 1
  name: Rubriclock Com Context
  property_count: 2
  slug: rubriclock-com-context
layout: provider
modified: '2026-12-21'
name: RubricLock - Veyra
nav: Providers
network: true
overview: 'RubricLock - Veyra is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Text Detection, Academic Tools, Assignment Grading, Exam Prep, and Developers.


  The RubricLock - Veyra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RubricLock - Veyra''s developer surface includes authentication, API reference, getting-started guide, documentation, pricing, support, and 14 more developer resources.'
plans:
- name: RubricLock - Veyra Plans Pricing
  plan_count: 1
  slug: rubriclock-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: RubricLock - Veyra Rate Limits
  slug: rubriclock-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: RubricLock - Veyra API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: rubriclock-com-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 18.4
      score: 18.7
      weight: 0.15
    base: 36.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.29
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.2
    catalog_earned_first_party: 16.0
    catalog_gap: 45.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 53.5
    discoverability: 66.1
    operational_transparency: 19.0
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RubricLock - Veyra Authentication
  slug: rubriclock-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RubricLock - Veyra Domain Security
  slug: rubriclock-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rubriclock-com
tags:
- AI Text Detection
- Academic Tools
- Assignment Grading
- Exam Prep
- Developers
website: https://rubriclock.com
---
