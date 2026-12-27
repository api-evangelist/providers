---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: documented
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
- description: ''
  name: SMS.ru API
  slug: sms-ru-api-2
- description: 'SMS.ru API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-10-28); not the provider''s own document.'
  name: SMS.ru API
  slug: sms-ru-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/sms-ru/capabilities/sms-ru-capability-edges.yml
  title: SMS.ru Business Capability Map
  type: CapabilityMap
  url: capabilities/sms-ru-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/sms-ru/rules/sms-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/sms-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/sms-ru/json-ld/sms-ru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sms-ru-context.jsonld
- group: design
  href: https://artifacts.apis.io/sms-ru/vocabulary/sms-ru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sms-ru-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sms-ru/data-model/sms-ru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sms-ru-data-model.yml
- group: design
  href: https://artifacts.apis.io/sms-ru/conformance/sms-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sms-ru-conformance.yml
- group: other
  href: https://artifacts.apis.io/sms-ru/hosts/sms-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sms-ru-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sms-ru/security/sms-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sms-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sms.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://sms.ru/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sms.ru/api
- group: commercial
  title: ''
  type: Pricing
  url: https://sms.ru/price
- group: operate
  title: ''
  type: Support
  url: https://sms.ru/contacts
- group: company
  title: ''
  type: Blog
  url: https://sms.ru/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sms.ru/oferta
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sms.ru/
- group: commercial
  href: https://artifacts.apis.io/sms-ru/terms/sms-ru-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sms-ru-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sms-ru/privacy/sms-ru-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sms-ru-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sms-ru/eligibility/sms-ru-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sms-ru-eligibility.yml
coverage:
  checked: '2026-10-28'
  detail: API documentation is HTML only and does not provide a machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://sms.ru/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: SMS.ru provides a mass SMS sending service across Russia, offering a personal account and an HTTP/SMTP API for sending SMS messages. Users can launch campaigns within 15 minutes, view transparent operator‑based pricing, and register an alphanumeric sender name. The platform supports bulk messaging, authentication via calls, balance checks, and cost estimation, catering to businesses needing reliable communication.
image: https://sms.ru/i/logo-blue-big.png
json_schemas:
- name: GetCallbackGetResponse
  property_count: 3
  slug: sms-ru-get-callback-get-response
- name: GetMyLimitResponse
  property_count: 4
  slug: sms-ru-get-my-limit-response
- name: GetSmsCostResponse
  property_count: 5
  slug: sms-ru-get-sms-cost-response
- name: GetSmsSendResponse
  property_count: 4
  slug: sms-ru-get-sms-send-response
- name: GetSmsStatusResponse
  property_count: 4
  slug: sms-ru-get-sms-status-response
- name: GetStoplistGetResponse
  property_count: 3
  slug: sms-ru-get-stoplist-get-response
jsonld:
- class_count: 10
  name: Sms Ru Context
  property_count: 10
  slug: sms-ru-context
layout: provider
modified: '2026-10-28'
name: SMS.ru
nav: Providers
network: true
overview: 'SMS.ru is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SMS, Messaging, and Russia.


  The SMS.ru catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SMS.ru''s developer surface includes documentation, API reference, pricing, support, engineering blog, and 14 more developer resources.'
random_paper: 15
rate_limits:
- limit_count: 0
  name: SMS.ru Rate Limits
  slug: sms-ru-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: SMS.ru API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: sms-ru-rules
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 20.4
      score: 12.2
      weight: 0.15
    base: 25.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.21
  coverage:
    artifact_dirs: 23
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 24.3
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.2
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sms-ru/sms-ru-2026-11-03T143354.png
security:
- kind: domain-security
  name: SMS.ru Domain Security
  slug: sms-ru-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sms-ru
tags:
- Company
- SMS
- Messaging
- Russia
website: https://sms.ru/
---
