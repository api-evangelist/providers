---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    consent_identity: false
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
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for Luma Financial Technologies platform.
  name: Luma Financial API
  slug: luma-financial-api
- baseURL: https://api.lumafintech.com
  baseurl_source: declared
  description: Luma Financial Technologies API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Luma Financial Technologies API
  slug: lumafintech-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/lumafintech/well-known/lumafintech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumafintech-well-known.yml
- group: design
  href: https://artifacts.apis.io/lumafintech/rules/lumafintech-rules.yml
  title: ''
  type: Spectral
  url: rules/lumafintech-rules.yml
- group: design
  href: https://artifacts.apis.io/lumafintech/json-ld/lumafintech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lumafintech-context.jsonld
- group: design
  href: https://artifacts.apis.io/lumafintech/vocabulary/lumafintech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lumafintech-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lumafintech/data-model/lumafintech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lumafintech-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lumafintech/authentication/lumafintech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumafintech-authentication.yml
- group: design
  href: https://artifacts.apis.io/lumafintech/conformance/lumafintech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumafintech-conformance.yml
- group: other
  href: https://artifacts.apis.io/lumafintech/hosts/lumafintech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumafintech-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumafintech/vendors/lumafintech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumafintech-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumafintech.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumafintech.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://lumafintech.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.lumafintech.com/
- group: auth
  href: https://artifacts.apis.io/lumafintech/security/lumafintech-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lumafintech-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lumafintech/security/lumafintech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumafintech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumafintech.com/
coverage:
  checked: '2026-12-16'
  detail: Docs site at https://docs.lumafintech.com/ returns HTML shell without machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.lumafintech.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Luma Financial Technologies provides a platform for learning, comparing, and managing structured financial products, including annuities and life insurance. The service offers tools for investors and advisors to evaluate cap-alts, understand product features, and integrate data-driven insights into financial planning workflows. Their website hosts detailed documentation, product overviews, and contact resources for support and partnership inquiries.
image: https://lumafintech.com/wp-content/uploads/2026/05/Luma-Financial-Technologies.png
json_schemas:
- name: PostApiExternalV2ProductsDeskAssignmentRequest
  property_count: 2
  slug: lumafintech-post-api-external-v2-products-desk-assignment-request
- name: PostApiExternalV2TradeIssuerOrdersTradecapturePreRequest
  property_count: 22
  slug: lumafintech-post-api-external-v2-trade-issuer-orders-tradecapture-pre-request
jsonld:
- class_count: 2
  name: Lumafintech Context
  property_count: 24
  slug: lumafintech-context
layout: provider
modified: '2026-12-15'
name: Luma Financial Technologies
nav: Providers
network: true
overview: 'Luma Financial Technologies is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Structured Products, Annuities, Life Insurance, and Investment Tools.


  The Luma Financial Technologies catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Luma Financial Technologies'' developer surface includes authentication, engineering blog, documentation, and 13 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Luma Financial Technologies API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: lumafintech-rules
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.88
      facet: regulatory
      mean: 16.6
      score: 22.5
      weight: 0.15
    base: 23.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.78
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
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
    regime: Insurance
    regime_id: insurance
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Luma Financial Technologies Authentication
  slug: lumafintech-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Luma Financial Technologies Domain Security
  slug: lumafintech-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Luma Financial Technologies Trust Center
  slug: lumafintech-trust-center
  summary_line: trust center published
slug: lumafintech
tags:
- Fintech
- Structured Products
- Annuities
- Life Insurance
- Investment Tools
- Company
website: https://lumafintech.com/
---
