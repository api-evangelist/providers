---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    event_surface_described: verified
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
  score: 20.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Structured hemp and cannabis regulatory data for all US states and DC.
  name: HempData API
  slug: hempdata-api
- baseURL: https://api.hempdata.io
  baseurl_source: declared
  description: Structured hemp and cannabis regulatory data for all 50 US states plus Washington DC. Machine-readable compliance information including legal status, THC/CBD limits, labeling requirements, testing sta
  name: HempData API API
  slug: hempdata-api-api
artifact_total: 15
asyncapis:
- description: ''
  name: Hempdata Io Webhooks
  slug: hempdata-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/hempdata-io/rules/hempdata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/hempdata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/hempdata-io/json-ld/hempdata-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hempdata-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/hempdata-io/vocabulary/hempdata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hempdata-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hempdata-io/conformance/hempdata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hempdata-io-conformance.yml
- group: design
  href: https://artifacts.apis.io/hempdata-io/asyncapi/hempdata-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hempdata-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hempdata-io/data-model/hempdata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hempdata-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://hempdata.io/security
- group: auth
  href: https://artifacts.apis.io/hempdata-io/authentication/hempdata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hempdata-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/hempdata-io/errors/hempdata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hempdata-io-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/hempdata-io/llms/hempdata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hempdata-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/hempdata-io/well-known/hempdata-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hempdata-io-security.txt
- group: auth
  href: https://artifacts.apis.io/hempdata-io/well-known/hempdata-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hempdata-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/hempdata-io/well-known/hempdata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hempdata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hempdata-io/hosts/hempdata-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hempdata-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/hempdata-io/vendors/hempdata-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hempdata-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://hempdata.io/status
- group: auth
  title: ''
  type: Security
  url: https://hempdata.io/security
- group: commercial
  title: ''
  type: Pricing
  url: https://hempdata.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://hempdata.io/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://hempdata.io/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.hempdata.io\
- group: auth
  href: https://artifacts.apis.io/hempdata-io/security/hempdata-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hempdata-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hempdata-io/security/hempdata-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hempdata-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hempdata-io/security/hempdata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hempdata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hempdata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.hempdata.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.hempdata.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://api.hempdata.io/playground
- group: start
  title: ''
  type: SignUp
  url: https://api.hempdata.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hempdata.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hempdata.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://hempdata.io/blog
created: '2026-11-11'
description: HempData provides free, citation‑backed data on U.S. hemp regulations, statutes, bills, and enforcement actions across all 50 states and DC. Their API offers endpoints for compliance checks, state profiles, and regulatory queries, all without signup or payment, supporting developers building hemp‑related applications.
image: https://hempdata.io/opengraph-image?478af5769144353c
json_schemas:
- name: ApiResponse_FreeKey
  property_count: 4
  slug: hempdata-io-api-response-free-key
- name: ComplianceCheckResult
  property_count: 26
  slug: hempdata-io-compliance-check-result
- name: ComplianceReformulateRequest
  property_count: 3
  slug: hempdata-io-compliance-reformulate-request
- name: ComplianceScanRequest
  property_count: 7
  slug: hempdata-io-compliance-scan-request
- name: WebhookCreateRequest
  property_count: 2
  slug: hempdata-io-webhook-create-request
- name: WidgetCheckRequest
  property_count: 5
  slug: hempdata-io-widget-check-request
jsonld:
- class_count: 37
  name: Hempdata Io Context
  property_count: 124
  slug: hempdata-io-context
layout: provider
modified: '2026-11-11'
name: HempData
nav: Providers
network: true
overview: 'HempData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Hemp, Compliance, Regulations, and Free.


  The HempData catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HempData''s developer surface includes authentication, pricing, changelog, documentation, API reference, getting-started guide, signup flow, and 25 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: HempData API Rules
  rule_count: 64
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 7
  slug: hempdata-io-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.87
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 46.5
    discoverability: 76.8
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hempdata-io/hempdata-io-2026-12-08T214353.png
security:
- kind: authentication
  name: HempData Authentication
  slug: hempdata-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: HempData Domain Security
  slug: hempdata-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HempData Vulnerability Disclosure
  slug: hempdata-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: HempData Trust Center
  slug: hempdata-io-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA
slug: hempdata-io
tags:
- Hemp
- Compliance
- Regulations
- Free
website: https://hempdata.io/
---
