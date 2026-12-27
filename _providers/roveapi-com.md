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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.roveapi.com
  baseurl_source: declared
  description: 'Rove API as documented publicly: 89 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Rove API
  slug: roveapi-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/roveapi-com/plans/roveapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roveapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/roveapi-com/rules/roveapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/roveapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/roveapi-com/json-ld/roveapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roveapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/roveapi-com/vocabulary/roveapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roveapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/roveapi-com/data-model/roveapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roveapi-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/roveapi-com/changelog/roveapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/roveapi-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/roveapi-com/conventions/roveapi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/roveapi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/roveapi-com/conventions/roveapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/roveapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/roveapi-com/security/roveapi-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/roveapi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roveapi-com/authentication/roveapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roveapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/roveapi-com/conformance/roveapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roveapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roveapi-com/llms/roveapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roveapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/roveapi-com/well-known/roveapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roveapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/roveapi-com/hosts/roveapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roveapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/roveapi-com/vendors/roveapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roveapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/roveapi-com/packages/roveapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/roveapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/roveapi-com/packages/roveapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/roveapi-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roveapi.com/terms
- group: operate
  title: ''
  type: Support
  url: https://roveapi.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.roveapi.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roveapi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://roveapi.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://roveapi.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://roveapi.com/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://roveapi.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://roveapi.com/docs/api
- group: auth
  href: https://artifacts.apis.io/roveapi-com/security/roveapi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/roveapi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roveapi-com/security/roveapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roveapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roveapi.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.roveapi.com/openapi.json
  - status: 401
    url: https://api.roveapi.com/mcp
  - status: 401
    url: https://roveapi.com/api/mcp
  - status: 200
    url: https://roveapi.com/
  reason: partner-login
  state: gated
created: '2026-11-23'
description: Rove provides a supervised browser platform that enables agents to drive real web browsers remotely. Users can view and control browser sessions in real time, approve actions, and integrate the service via API keys. The service offers pricing plans, documentation, and a status page, and is built by Noncelogic. It targets platforms needing automated web interactions with human oversight.
image: https://roveapi.com/opengraph-image?d65cb6c554f56825
json_schemas:
- name: DeleteV1BrowserSessionSessionidPoppyPoppysessionidResponse
  property_count: 5
  slug: roveapi-com-delete-v1-browser-session-sessionid-poppy-poppysessionid-response
- name: GetV1BrowserSessionSessionidPoppyPoppysessionidResponse
  property_count: 10
  slug: roveapi-com-get-v1-browser-session-sessionid-poppy-poppysessionid-response
- name: GetV1BrowserSessionSessionidPoppyResponse
  property_count: 10
  slug: roveapi-com-get-v1-browser-session-sessionid-poppy-response
- name: PostV1BrowserSessionSessionidPoppyPoppysessionidSignInRespon
  property_count: 10
  slug: roveapi-com-post-v1-browser-session-sessionid-poppy-poppysessionid-sign-in-respon
- name: PostV1BrowserSessionSessionidPoppyRequest
  property_count: 6
  slug: roveapi-com-post-v1-browser-session-sessionid-poppy-request
- name: PostV1BrowserSessionSessionidPoppyResponse
  property_count: 10
  slug: roveapi-com-post-v1-browser-session-sessionid-poppy-response
jsonld:
- class_count: 40
  name: Roveapi Com Context
  property_count: 68
  slug: roveapi-com-context
layout: provider
modified: '2026-11-23'
name: Rove
nav: Providers
network: true
overview: 'Rove is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Browser, Supervised, and Platform.


  The Rove catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rove''s developer surface includes changelog, authentication, support, pricing, documentation, getting-started guide, API reference, and 22 more developer resources.'
plans:
- name: Rove Plans Pricing
  plan_count: 2
  slug: roveapi-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Rove API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 3
  slug: roveapi-com-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 42.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.17
  coverage:
    artifact_dirs: 21
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 51.2
    discoverability: 83.9
    operational_transparency: 38.1
  previous_composite: 44.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Rove Authentication
  slug: roveapi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Rove Domain Security
  slug: roveapi-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Rove Vulnerability Disclosure
  slug: roveapi-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: roveapi-com
tags:
- Artificial Intelligence
- Automation
- Browser
- Supervised
- Platform
website: https://roveapi.com/
---
