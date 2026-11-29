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
    agentic_commerce: platform
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.8
  scored_at: '2026-11-28'
api_count: 3
apis:
- baseURL: https://login.tado.com
  baseurl_source: spec
  description: tado provides a REST API for accessing thermostat and climate data, documented in their help center.
  name: tado API
  slug: tado-api
- baseURL: https://login.tado.com
  baseurl_source: declared
  description: The Me API from tado — 1 operation(s) for me.
  name: tado Me API
  phrasing_intents:
  - id: get_api_v2_me
    intent: Get my tado account profile
    question: How do I check which account my API token belongs to?
  phrasing_ops: 1
  slug: tado-me-api
- baseURL: https://login.tado.com
  baseurl_source: declared
  description: The Oauth2 API from tado — 1 operation(s) for oauth2.
  name: tado Oauth2 API
  phrasing_intents:
  - id: post_oauth2_oauth2id
    intent: Start a device authorization flow
    question: How do I start the device authorization flow for a new tado device?
  phrasing_ops: 1
  slug: tado-oauth2-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/tado/rules/tado-rules.yml
  title: ''
  type: Spectral
  url: rules/tado-rules.yml
- group: design
  href: https://artifacts.apis.io/tado/json-ld/tado-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tado-context.jsonld
- group: design
  href: https://artifacts.apis.io/tado/vocabulary/tado-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tado-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tado/data-model/tado-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tado-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tado/security/tado-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tado-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/tado/conformance/tado-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tado-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tado/llms/tado-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tado-llms.txt
- group: auth
  href: https://artifacts.apis.io/tado/well-known/tado-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tado-support-security.txt
- group: auth
  href: https://artifacts.apis.io/tado/well-known/tado-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tado-status-security.txt
- group: auth
  href: https://artifacts.apis.io/tado/well-known/tado-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tado-help-security.txt
- group: agent
  href: https://artifacts.apis.io/tado/well-known/tado-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tado-well-known.yml
- group: other
  href: https://artifacts.apis.io/tado/hosts/tado-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tado-hosts.yml
- group: other
  href: https://artifacts.apis.io/tado/vendors/tado-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tado-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tado.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.tado.com/de/newsletter/sign-up
- group: company
  title: ''
  type: Newsroom
  url: https://www.tado.com/en/press
- group: auth
  href: https://artifacts.apis.io/tado/security/tado-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tado-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tado/security/tado-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tado-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tado.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tado.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://www.tado.com/en
- group: docs
  title: ''
  type: APIReference
  url: https://www.tado.com/en
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tado.com/en
- group: operate
  title: ''
  type: Support
  url: https://help.tado.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.tado.com/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tado.com/en/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tado.com/en/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/tado/terms/tado-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tado-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tado/privacy/tado-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tado-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tado/eligibility/tado-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tado-eligibility.yml
coverage:
  checked: '2026-10-13'
  detail: Help center pages describe rate limits but no machine‑readable OpenAPI or other contract is available.
  evidence:
  - status: 200
    url: https://help.tado.com/en/articles/12165739-limitation-for-rest-api-usage.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: tado provides smart heating and cooling solutions that enable users to control thermostats, radiators, boilers, underfloor heating, and air conditioners via a mobile app. The platform offers energy savings of up to 22% on average, integrates with smart EV charging, and supports smart energy tariffs. With a focus on user-friendly automation, tado helps households reduce heating costs and improve comfort through intelligent climate control.
image: https://cdn.prod.website-files.com/673cb42d9d8ef472d0dacc28/67a0852c8af3b17fb7861937_tado_logo.avif
json_schemas:
- name: PostOauth2Oauth2IdResponse
  property_count: 6
  slug: tado-post-oauth2-oauth2-id-response
jsonld:
- class_count: 1
  name: Tado Context
  property_count: 6
  slug: tado-context
layout: provider
modified: '2026-10-13'
name: tado
nav: Providers
network: true
overview: 'tado is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Me API, Oauth2 API, and 1 more. Tagged areas include Company, Smart Home, Heating, Energy Saving, and IoT.


  The tado catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  tado''s developer surface includes signup flow, documentation, API reference, getting-started guide, support, engineering blog, and 24 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: tado API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: tado-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.1
      facet: regulatory
      mean: 13.2
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.26
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 20.9
    developer_ergonomics: 45.2
    discoverability: 82.1
    operational_transparency: 23.8
  previous_composite: 36.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 20.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tado/tado-2026-11-03T144305.png
security:
- kind: domain-security
  name: tado Domain Security
  slug: tado-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: tado Vulnerability Disclosure
  slug: tado-vulnerability-disclosure
  summary_line: no policy recorded
slug: tado
tags:
- Company
- Smart Home
- Heating
- Energy Saving
- IoT
website: https://www.tado.com
---
