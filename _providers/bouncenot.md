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
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Email verification API for signup, CRM, and backend workflows. Validates syntax, MX, SMTP reachability, disposable and catch‑all signals.
  name: Email Verification API
  slug: email-verification-api
- baseURL: https://bouncenot.com
  baseurl_source: declared
  description: BounceNot API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: BounceNot API
  slug: bouncenot-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/bouncenot/plans/bouncenot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bouncenot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bouncenot/rules/bouncenot-rules.yml
  title: ''
  type: Spectral
  url: rules/bouncenot-rules.yml
- group: design
  href: https://artifacts.apis.io/bouncenot/json-ld/bouncenot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bouncenot-context.jsonld
- group: design
  href: https://artifacts.apis.io/bouncenot/vocabulary/bouncenot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bouncenot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bouncenot/data-model/bouncenot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bouncenot-data-model.yml
- group: design
  href: https://artifacts.apis.io/bouncenot/conformance/bouncenot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bouncenot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bouncenot/llms/bouncenot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bouncenot-llms.txt
- group: other
  href: https://artifacts.apis.io/bouncenot/hosts/bouncenot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bouncenot-hosts.yml
- group: other
  href: https://artifacts.apis.io/bouncenot/vendors/bouncenot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bouncenot-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bouncenot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bouncenot.com/privacy
- group: auth
  href: https://artifacts.apis.io/bouncenot/security/bouncenot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bouncenot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bouncenot.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://bouncenot.com/users/new
- group: docs
  title: ''
  type: APIReference
  url: https://bouncenot.com/email-validation-api
- group: docs
  title: ''
  type: Documentation
  url: https://bouncenot.com/email-validation-api
- group: commercial
  title: ''
  type: Pricing
  url: https://bouncenot.com/pricing
- group: operate
  title: ''
  type: Support
  url: mailto:support@bouncenot.com
coverage:
  checked: '2026-12-04'
  detail: The API documentation is HTML with examples but no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://bouncenot.com/email-validation-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: BounceNot provides a pay‑as‑you‑go email verification service that validates individual email addresses or bulk lists. It checks syntax, domain MX records, SMTP reachability, and flags disposable or catch‑all addresses. Users can upload CSV files or call the API directly, receiving real‑time validation results. The service offers 100 free validations to start and charges $0.01 per email thereafter, with no subscription required and credits that never expire. This enables marketers, developers, and businesses to maintain clean mailing lists and protect sender reputation.
image: https://bouncenot.com/images/og-image.png
json_schemas:
- name: GetApiV1ListsIdEmailsResponse
  property_count: 2
  slug: bouncenot-get-api-v1-lists-id-emails-response
- name: GetApiV1ValidateNameExampleComResponse
  property_count: 2
  slug: bouncenot-get-api-v1-validate-name-example-com-response
- name: GetApiV1ValidateSupportExampleComResponse
  property_count: 10
  slug: bouncenot-get-api-v1-validate-support-example-com-response
- name: PostApiV1ValidateRequest
  property_count: 1
  slug: bouncenot-post-api-v1-validate-request
- name: PostApiV1ValidateResponse
  property_count: 10
  slug: bouncenot-post-api-v1-validate-response
jsonld:
- class_count: 5
  name: Bouncenot Context
  property_count: 13
  slug: bouncenot-context
layout: provider
modified: '2026-12-04'
name: BounceNot
nav: Providers
network: true
overview: 'BounceNot is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Email Verification, Data Validation, Marketing, and Software-as-a-Service.


  The BounceNot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BounceNot''s developer surface includes getting-started guide, API reference, documentation, pricing, support, and 13 more developer resources.'
plans:
- name: BounceNot Plans Pricing
  plan_count: 3
  slug: bouncenot-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: BounceNot API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: bouncenot-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 34.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.45
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 28.5
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 34.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BounceNot Domain Security
  slug: bouncenot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bouncenot
tags:
- Email Verification
- Data Validation
- Marketing
- Software-as-a-Service
website: https://bouncenot.com/
---
