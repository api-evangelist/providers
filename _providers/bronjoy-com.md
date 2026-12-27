---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Bronjoy platform
  name: Bronjoy API
  slug: bronjoy-api
- baseURL: https://api.bronjoy.com/api
  baseurl_source: declared
  conformant_ops: 2
  description: 'Bronjoy Api-spec API: 313 operations.'
  name: Bronjoy Api-spec API
  slug: bronjoy-api-spec-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/bronjoy-com/rules/bronjoy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bronjoy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bronjoy-com/json-ld/bronjoy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bronjoy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/bronjoy-com/vocabulary/bronjoy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bronjoy-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bronjoy-com/conformance/bronjoy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bronjoy-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/bronjoy-com/plans/bronjoy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bronjoy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bronjoy-com/data-model/bronjoy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bronjoy-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/bronjoy-com/authentication/bronjoy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bronjoy-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/bronjoy-com/errors/bronjoy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bronjoy-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/bronjoy-com/llms/bronjoy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bronjoy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bronjoy-com/hosts/bronjoy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bronjoy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bronjoy-com/vendors/bronjoy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bronjoy-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bronjoy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bronjoy.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://bronjoy.com/business/pricing
- group: start
  title: ''
  type: Login
  url: https://bronjoy.com/login
- group: other
  title: ''
  type: Leadership
  url: https://bronjoy.com/bukhara/education/team
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bronjoy.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bronjoy.com/api-reference
- group: auth
  href: https://artifacts.apis.io/bronjoy-com/security/bronjoy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bronjoy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bronjoy.com/
- group: commercial
  href: https://artifacts.apis.io/bronjoy-com/terms/bronjoy-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bronjoy-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bronjoy-com/privacy/bronjoy-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bronjoy-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bronjoy-com/eligibility/bronjoy-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bronjoy-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bronjoy-com/ai-preferences/bronjoy-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bronjoy-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bronjoy-com/data-license/bronjoy-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bronjoy-com-data-license.yml
created: '2026-11-03'
description: Bronjoy is a platform that enables users in Uzbekistan to find and book appointments at over 24,000 salons, clinics, and service venues. The service provides detailed information such as addresses, opening hours, phone numbers, and online booking options where available, helping customers quickly schedule services across the country.
image: https://bronjoy.com/logo.png
json_schemas:
- name: AppointmentResource
  property_count: 34
  slug: bronjoy-com-appointment-resource
- name: CreateOrganizationRequest
  property_count: 19
  slug: bronjoy-com-create-organization-request
- name: OrganizationProfileResource
  property_count: 46
  slug: bronjoy-com-organization-profile-resource
- name: OrganizationResource
  property_count: 34
  slug: bronjoy-com-organization-resource
- name: SubscriptionResource
  property_count: 20
  slug: bronjoy-com-subscription-resource
- name: UpdateOrganizationProfileRequest
  property_count: 24
  slug: bronjoy-com-update-organization-profile-request
jsonld:
- class_count: 120
  name: Bronjoy Com Context
  property_count: 371
  slug: bronjoy-com-context
layout: provider
modified: '2026-11-03'
name: Bronjoy
nav: Providers
network: true
overview: 'Bronjoy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Api-spec API, and 1 more. Tagged areas include Company, Booking, Uzbekistan, Salon, and Healthcare.


  The Bronjoy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bronjoy''s developer surface includes authentication, pricing, documentation, API reference, and 21 more developer resources.'
plans:
- name: Bronjoy Plans Pricing
  plan_count: 2
  slug: bronjoy-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Bronjoy API Rules
  rule_count: 39
  severity_counts:
    error: 26
    hint: 0
    info: 4
    warn: 9
  slug: bronjoy-com-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 44.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.49
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - uzbekistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Bronjoy Authentication
  slug: bronjoy-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Bronjoy Domain Security
  slug: bronjoy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bronjoy-com
tags:
- Company
- Booking
- Uzbekistan
- Salon
- Healthcare
website: https://bronjoy.com/
---
