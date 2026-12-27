---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
api_count: 2
apis:
- description: Dyneti provides credit card scanning SDKs; API documentation is hosted at docs.dyneti.com but no machine‑readable contract was found.
  name: Dyneti API
  slug: dyneti-api
- baseURL: https://api.dyneti.com
  baseurl_source: declared
  description: Dyneti Technologies API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Dyneti Technologies API
  slug: dyneti-technologies-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/dyneti-technologies/plans/dyneti-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dyneti-technologies-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dyneti-technologies/rules/dyneti-technologies-rules.yml
  title: ''
  type: Spectral
  url: rules/dyneti-technologies-rules.yml
- group: design
  href: https://artifacts.apis.io/dyneti-technologies/json-ld/dyneti-technologies-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dyneti-technologies-context.jsonld
- group: design
  href: https://artifacts.apis.io/dyneti-technologies/vocabulary/dyneti-technologies-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dyneti-technologies-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dyneti-technologies/data-model/dyneti-technologies-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dyneti-technologies-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dyneti-technologies/changelog/dyneti-technologies-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dyneti-technologies-changelog.yml
- group: auth
  href: https://artifacts.apis.io/dyneti-technologies/authentication/dyneti-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dyneti-technologies-authentication.yml
- group: design
  href: https://artifacts.apis.io/dyneti-technologies/conformance/dyneti-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dyneti-technologies-conformance.yml
- group: other
  href: https://artifacts.apis.io/dyneti-technologies/hosts/dyneti-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dyneti-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/dyneti-technologies/vendors/dyneti-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dyneti-technologies-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dyneti.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://dyneti.com/plans
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.dyneti.com/release-notes/ios
- group: company
  title: ''
  type: Blog
  url: https://dyneti.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dyneti.com/
- group: auth
  href: https://artifacts.apis.io/dyneti-technologies/security/dyneti-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dyneti-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.dyneti.com
created: '2026-12-15'
description: Dyneti Technologies provides market-leading credit card scanning software and SDKs for mobile applications, enabling developers to integrate PCI‑compliant fraud detection with a small binary footprint. Their DyScan solution reduces fraud by over 50% and offers easy integration across iOS and Android platforms. Backed by Y‑Combinator, Dyneti focuses on secure, high‑performance payment data processing for enterprises and fintech innovators.
image: https://cdn.prod.website-files.com/6667b1cc4cc2107037eb6d5b/68bb1dd5cb6fac6e2e8869db_Dyneti_Tech_Share.jpg
json_schemas:
- name: GetDisputesImageScanidResponse
  property_count: 1
  slug: dyneti-technologies-get-disputes-image-scanid-response
- name: GetDisputesProofYourProofRequestIdHereResponse
  property_count: 1
  slug: dyneti-technologies-get-disputes-proof-your-proof-request-id-here-response
- name: GetReviewsBResponse
  property_count: 1
  slug: dyneti-technologies-get-reviews-bresponse
- name: GetScansCheckResponse
  property_count: 5
  slug: dyneti-technologies-get-scans-check-response
- name: PostChargebacksRequest
  property_count: 6
  slug: dyneti-technologies-post-chargebacks-request
- name: PostReviewsBResponse
  property_count: 1
  slug: dyneti-technologies-post-reviews-bresponse
jsonld:
- class_count: 8
  name: Dyneti Technologies Context
  property_count: 14
  slug: dyneti-technologies-context
layout: provider
modified: '2026-12-15'
name: Dyneti Technologies
nav: Providers
network: true
overview: 'Dyneti Technologies is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Credit Card Scanning, Fraud Prevention, Checkout Conversion, and Payments.


  The Dyneti Technologies catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dyneti Technologies'' developer surface includes changelog, authentication, pricing, engineering blog, documentation, and 12 more developer resources.'
plans:
- name: Dyneti Technologies Plans Pricing
  plan_count: 4
  slug: dyneti-technologies-plans-pricing
- name: Dyneti Technologies Plans
  plan_count: 0
  slug: dyneti-technologies-plans
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Dyneti Technologies API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: dyneti-technologies-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 19.5
      score: 15.3
      weight: 0.15
    base: 29.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.09
  coverage:
    artifact_dirs: 17
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 29.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dyneti Technologies Authentication
  slug: dyneti-technologies-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dyneti Technologies Domain Security
  slug: dyneti-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dyneti-technologies
tags:
- Credit Card Scanning
- Fraud Prevention
- Checkout Conversion
- Payments
website: http://www.dyneti.com
---
