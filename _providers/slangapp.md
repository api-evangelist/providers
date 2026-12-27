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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.demo.slangapp.com
  baseurl_source: declared
  description: Slang API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Slang API
  slug: slangapp-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/slangapp/plans/slangapp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slangapp-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/slangapp/rules/slangapp-rules.yml
  title: ''
  type: Spectral
  url: rules/slangapp-rules.yml
- group: design
  href: https://artifacts.apis.io/slangapp/json-ld/slangapp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slangapp-context.jsonld
- group: design
  href: https://artifacts.apis.io/slangapp/vocabulary/slangapp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slangapp-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/slangapp/data-model/slangapp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slangapp-data-model.yml
- group: design
  href: https://artifacts.apis.io/slangapp/conformance/slangapp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slangapp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/slangapp/llms/slangapp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slangapp-llms.txt
- group: auth
  href: https://artifacts.apis.io/slangapp/well-known/slangapp-learn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slangapp-learn-security.txt
- group: agent
  href: https://artifacts.apis.io/slangapp/well-known/slangapp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slangapp-well-known.yml
- group: other
  href: https://artifacts.apis.io/slangapp/hosts/slangapp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slangapp-hosts.yml
- group: other
  href: https://artifacts.apis.io/slangapp/vendors/slangapp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slangapp-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slangapp.com/pack-your-progress/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slangapp.com/privacy-policy/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://slangapp.com/pricing-b2b
- group: other
  title: ''
  type: Leadership
  url: https://slangapp.com/courses/leadership
- group: company
  title: ''
  type: Blog
  url: https://slangapp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.slangapp.com/category/79-setup
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.slangapp.com/
- group: auth
  href: https://artifacts.apis.io/slangapp/security/slangapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slangapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slangapp.com
coverage:
  checked: '2026-12-18'
  detail: Documentation is public HTML but provides no machine‑readable API contract.
  evidence:
  - status: 200
    url: https://docs.slangapp.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Slang provides comprehensive corporate English training solutions, combining specialized content, AI‑powered learning, live online classes, and detailed reporting tools to help companies improve workplace communication and measure language skill development across teams and roles. The platform offers role‑specific curricula, progress tracking, and analytics for HR and learning departments, aiming to enhance global collaboration and business outcomes through effective language proficiency.
json_schemas:
- name: GetIntegrationsV1TiersResponse
  property_count: 7
  slug: slangapp-get-integrations-v1-tiers-response
- name: GetIntegrationsV1UsersEmailResponse
  property_count: 8
  slug: slangapp-get-integrations-v1-users-email-response
- name: GetIntegrationsV1UsersEmailTestsResponse
  property_count: 6
  slug: slangapp-get-integrations-v1-users-email-tests-response
- name: PatchIntegrationsV1UsersEmailResponse
  property_count: 9
  slug: slangapp-patch-integrations-v1-users-email-response
- name: PostIntegrationsV1UsersRequest
  property_count: 4
  slug: slangapp-post-integrations-v1-users-request
- name: PostIntegrationsV1UsersResponse
  property_count: 9
  slug: slangapp-post-integrations-v1-users-response
jsonld:
- class_count: 10
  name: Slangapp Context
  property_count: 18
  slug: slangapp-context
layout: provider
modified: '2026-12-17'
name: Slang
nav: Providers
network: true
overview: 'Slang is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include English training, Corporate Learning, LMS, Online Classes, and AI‑powered practice.


  The Slang catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Slang''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: Slang Plans Pricing
  plan_count: 8
  slug: slangapp-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Slang API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: slangapp-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 18.4
      score: 20.9
      weight: 0.15
    base: 33.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.5
  coverage:
    artifact_dirs: 17
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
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
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Slang Domain Security
  slug: slangapp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slangapp
tags:
- English training
- Corporate Learning
- LMS
- Online Classes
- AI‑powered practice
- Professional Development
website: https://slangapp.com
---
