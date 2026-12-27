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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Inclusify accessibility widget and agent services as described in the documentation.
  name: Inclusify API
  slug: inclusify-api
- baseURL: https://app.inclusifyapp.com
  baseurl_source: declared
  description: 'Inclusify API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Inclusify API
  slug: inclusifyapp-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/inclusifyapp-com/plans/inclusifyapp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inclusifyapp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inclusifyapp-com/rules/inclusifyapp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/inclusifyapp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/inclusifyapp-com/json-ld/inclusifyapp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inclusifyapp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/inclusifyapp-com/vocabulary/inclusifyapp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inclusifyapp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inclusifyapp-com/data-model/inclusifyapp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inclusifyapp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/inclusifyapp-com/conformance/inclusifyapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inclusifyapp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inclusifyapp-com/llms/inclusifyapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inclusifyapp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/inclusifyapp-com/well-known/inclusifyapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inclusifyapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/inclusifyapp-com/hosts/inclusifyapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inclusifyapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/inclusifyapp-com/vendors/inclusifyapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inclusifyapp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inclusifyapp.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.inclusifyapp.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inclusifyapp.com/privacy
- group: auth
  href: https://artifacts.apis.io/inclusifyapp-com/security/inclusifyapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inclusifyapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inclusifyapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://inclusifyapp.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://inclusifyapp.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://inclusifyapp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://inclusifyapp.com/scan
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://inclusifyapp.com/api/mcp
  - status: 401
    url: https://partners.inclusifyapp.com/api/mcp
  - status: 200
    url: https://inclusifyapp.com/
  reason: partner-login
  state: gated
created: '2026-11-12'
description: Inclusify provides web accessibility software that scans, fixes, and documents WCAG and ADA compliance issues. It offers automated audits, remediation tracking, a visitor widget, and compliance reporting for websites, with free and paid plans.
image: https://inclusifyapp.com/og.png
json_schemas:
- name: GetApiAgentLoginResponse
  property_count: 4
  slug: inclusifyapp-com-get-api-agent-login-response
- name: GetApiAgentScanResponse
  property_count: 4
  slug: inclusifyapp-com-get-api-agent-scan-response
- name: GetApiPublicScanResponse
  property_count: 12
  slug: inclusifyapp-com-get-api-public-scan-response
- name: PostApiAgentLoginRequest
  property_count: 2
  slug: inclusifyapp-com-post-api-agent-login-request
- name: PostApiAgentRegisterRequest
  property_count: 3
  slug: inclusifyapp-com-post-api-agent-register-request
- name: PostApiAgentScanResponse
  property_count: 4
  slug: inclusifyapp-com-post-api-agent-scan-response
jsonld:
- class_count: 6
  name: Inclusifyapp Com Context
  property_count: 19
  slug: inclusifyapp-com-context
layout: provider
modified: '2026-11-12'
name: Inclusify
nav: Providers
network: true
overview: 'Inclusify is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Accessibility, Web, Compliance, Software-as-a-Service, and WCAG.


  The Inclusify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inclusify''s developer surface includes signup flow, documentation, pricing, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: Inclusify Plans Pricing
  plan_count: 4
  slug: inclusifyapp-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Inclusify API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: inclusifyapp-com-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 33.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.84
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 33.8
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inclusifyapp-com/inclusifyapp-com-2026-12-08T220313.png
security:
- kind: domain-security
  name: Inclusify Domain Security
  slug: inclusifyapp-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: inclusifyapp-com
tags:
- Accessibility
- Web
- Compliance
- Software-as-a-Service
- WCAG
website: https://inclusifyapp.com/
---
