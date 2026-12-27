---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Pillwise Agentic Access
  operation_count: 21
  slug: pillwise-dev-agentic-access
  summary_line: 21 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.pillwise.dev
  baseurl_source: declared
  description: The Cabinet API from Pillwise — 8 operation(s) for cabinet.
  name: Pillwise Cabinet API
  slug: pillwise-dev-cabinet-api
- baseURL: https://api.pillwise.dev
  baseurl_source: declared
  description: The Index API from Pillwise — 10 operation(s) for index.
  name: Pillwise Index API
  slug: pillwise-dev-index-api
- baseURL: https://api.pillwise.dev
  baseurl_source: declared
  description: The Meta API from Pillwise — 1 operation(s) for meta.
  name: Pillwise Meta API
  slug: pillwise-dev-meta-api
- baseURL: https://api.pillwise.dev
  baseurl_source: declared
  description: Outbound POST to the HTTPS URL you registered, signed with the `whsec_…` secret shown once at create. `X-Pillwise-Signature` is `t=<unix seconds>,v1=<hex>`, where v1 is HMAC-SHA256 of `<t>.<raw body>`
  name: Pillwise Webhooks API
  slug: pillwise-dev-webhooks-api
artifact_total: 17
asyncapis:
- description: ''
  name: Pillwise Dev Webhooks
  slug: pillwise-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/pillwise-dev/agentic-access/pillwise-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pillwise-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pillwise-dev/plans/pillwise-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pillwise-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pillwise-dev/rules/pillwise-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/pillwise-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/pillwise-dev/json-ld/pillwise-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pillwise-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/pillwise-dev/vocabulary/pillwise-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pillwise-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pillwise-dev/asyncapi/pillwise-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pillwise-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pillwise-dev/data-model/pillwise-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pillwise-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pillwise-dev/changelog/pillwise-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pillwise-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/pillwise-dev/conventions/pillwise-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pillwise-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/pillwise-dev/conventions/pillwise-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pillwise-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pillwise-dev/authentication/pillwise-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pillwise-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/pillwise-dev/errors/pillwise-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pillwise-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pillwise-dev/conformance/pillwise-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pillwise-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pillwise-dev/llms/pillwise-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pillwise-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/pillwise-dev/hosts/pillwise-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pillwise-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/pillwise-dev/vendors/pillwise-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pillwise-dev-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://pillwise.dev/changelog
- group: auth
  href: https://artifacts.apis.io/pillwise-dev/security/pillwise-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pillwise-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pillwise.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://pillwise.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pillwise.dev/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://pillwise.dev/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://pillwise.dev/contact
- group: company
  title: ''
  type: Blog
  url: https://pillwise.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pillwise.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pillwise.dev/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pillwise.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pillwise.dev/legal/privacy
- group: build
  title: ''
  type: Postman
  url: https://pillwise.dev/openapi.json
created: '2026-11-20'
description: Pillwise provides a medication lookup API for health applications, offering searchable drug data, strength, form, and route information with up-to-date catalog maintenance. Their service includes a free sandbox for up to 500 lookups per month and tiered pricing for production use. Pillwise aims to eliminate the need for developers to maintain their own drug databases, ensuring accurate, dated answers and compliance with HIPAA via a BAA for their Cabinet product.
image: https://pillwise.dev/brand/og.png
json_schemas:
- name: CabinetItemWrite
  property_count: 3
  slug: pillwise-dev-cabinet-item-write
- name: FormOptions
  property_count: 4
  slug: pillwise-dev-form-options
- name: MemberView
  property_count: 12
  slug: pillwise-dev-member-view
- name: Presentation
  property_count: 12
  slug: pillwise-dev-presentation
- name: Recall
  property_count: 12
  slug: pillwise-dev-recall
- name: Shortage
  property_count: 10
  slug: pillwise-dev-shortage
jsonld:
- class_count: 16
  name: Pillwise Dev Context
  property_count: 71
  slug: pillwise-dev-context
layout: provider
modified: '2026-11-20'
name: Pillwise
nav: Providers
network: true
overview: 'Pillwise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Cabinet API, Index API, Meta API, and 1 more. Tagged areas include Health, Medication, Lookup, and Healthcare.


  The Pillwise catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pillwise''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 22 more developer resources.'
plans:
- name: Pillwise Plans Pricing
  plan_count: 16
  slug: pillwise-dev-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Pillwise API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 3
  slug: pillwise-dev-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.57
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 51.2
    discoverability: 64.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 75.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pillwise Authentication
  slug: pillwise-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pillwise Domain Security
  slug: pillwise-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pillwise-dev
tags:
- Health
- Medication
- Lookup
- Healthcare
website: https://pillwise.dev/
---
