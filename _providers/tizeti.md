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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.tizeti.com
  baseurl_source: declared
  description: The Wificall Developer API from Tizeti lets applications place voice calls between Nigerian numbers over the Wificall network, retrieve and filter call history, read the logged-in user and the subscri
  name: Wificall Developer API
  slug: wificall-developer-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/tizeti/plans/tizeti-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tizeti-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tizeti/rules/tizeti-rules.yml
  title: ''
  type: Spectral
  url: rules/tizeti-rules.yml
- group: design
  href: https://artifacts.apis.io/tizeti/json-ld/tizeti-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tizeti-context.jsonld
- group: design
  href: https://artifacts.apis.io/tizeti/vocabulary/tizeti-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tizeti-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tizeti/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tizeti/data-model/tizeti-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tizeti-data-model.yml
- group: design
  href: https://artifacts.apis.io/tizeti/conventions/tizeti-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tizeti-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tizeti/authentication/tizeti-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tizeti-authentication.yml
- group: design
  href: https://artifacts.apis.io/tizeti/lifecycle/tizeti-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tizeti-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tizeti/errors/tizeti-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tizeti-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tizeti/conformance/tizeti-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tizeti-conformance.yml
- group: other
  href: https://artifacts.apis.io/tizeti/hosts/tizeti-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tizeti-hosts.yml
- group: build
  href: https://artifacts.apis.io/tizeti/integrations/tizeti-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tizeti-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.tizeti.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wificall.ng/developer.html
- group: docs
  title: ''
  type: Documentation
  url: https://wificall.ng/documentation.html
- group: docs
  title: ''
  type: APIReference
  url: https://wificall.ng/documentation.html
- group: commercial
  title: ''
  type: Pricing
  url: https://wificall.ng/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wificall.ng/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wificall.ng/policy.html
- group: operate
  title: ''
  type: Support
  url: https://wificall.ng/faq.html
- group: company
  title: ''
  type: Blog
  url: https://wifi.com.ng/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.tizeti.com/news/
- group: company
  title: ''
  type: Twitter
  url: https://www.twitter.com/tizeti
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tizeti-network-limited-wifi-com-ng-
- group: auth
  href: https://artifacts.apis.io/tizeti/security/tizeti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tizeti-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://wificall.ng/policy.html
- group: other
  title: ''
  type: DataResidency
  url: https://wificall.ng/policy.html
created: '2026-12-24'
description: Tizeti (Tizeti Network Limited, Lagos, Nigeria) is a Y Combinator-backed internet service provider that builds solar-powered Wi-Fi base stations to deliver affordable unlimited broadband to homes, businesses, events and public hotspots across Africa, sold under the Wifi.com.ng and GhanaWiFi brands. Its Wificall VoIP product publishes a developer API on api.tizeti.com for placing calls, reading call history, listing subscription plans, initializing payments and sending voice OTP codes.
image: https://www.tizeti.com/wp-content/uploads/2017/01/Tizeti-Logo-.png
json_schemas:
- name: GetDevelopersV1WificallActiveuserdetailsResponse
  property_count: 8
  slug: tizeti-get-developers-v1-wificall-activeuserdetails-response
- name: GetDevelopersV1WificallRecentcallsPagenumberResponse
  property_count: 5
  slug: tizeti-get-developers-v1-wificall-recentcalls-pagenumber-response
- name: PostDevelopersV1DevCallRequest
  property_count: 4
  slug: tizeti-post-developers-v1-dev-call-request
- name: PostDevelopersV1InitializeRequest
  property_count: 3
  slug: tizeti-post-developers-v1-initialize-request
- name: PostDevelopersV1WificallOtpRequest
  property_count: 2
  slug: tizeti-post-developers-v1-wificall-otp-request
- name: PostDevelopersV1WificallSigninRequest
  property_count: 2
  slug: tizeti-post-developers-v1-wificall-signin-request
jsonld:
- class_count: 13
  name: Tizeti Context
  property_count: 26
  slug: tizeti-context
layout: provider
modified: '2026-12-24'
name: Tizeti
nav: Providers
network: true
overview: 'Tizeti is listed with 1 API on the [APIs.io](https://apis.io/) network: Wificall Developer API. Tagged areas include Company, Internet Service Provider, Telecommunications, Wi-Fi, and VoIP.


  The Tizeti catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tizeti''s developer surface includes authentication, documentation, API reference, pricing, support, engineering blog, and 22 more developer resources.'
plans:
- name: Tizeti Plans Pricing
  plan_count: 4
  slug: tizeti-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Tizeti Rate Limits
  slug: tizeti-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Tizeti API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: tizeti-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 20.4
      score: 23.3
      weight: 0.15
    base: 36.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.49
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 45.9
    discoverability: 67.9
    operational_transparency: 0.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tizeti Authentication
  slug: tizeti-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tizeti Domain Security
  slug: tizeti-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: tizeti-developers-make-phone-call
  slug: tizeti-developers-make-phone-call
  url: https://artifacts.apis.io/tizeti/skills/tizeti-developers-make-phone-call.md
slug: tizeti
tags:
- Company
- Internet Service Provider
- Telecommunications
- Wi-Fi
- VoIP
- Voice Calls
- OTP
- Nigeria
- Africa
website: https://www.tizeti.com/
---
