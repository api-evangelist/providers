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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the AirSign e-signature platform.
  name: AirSign API
  slug: airsign-api
- baseURL: https://api.airsign.com.au
  baseurl_source: declared
  description: AirSign is an Australian e-signature platform. The REST API lets you create signing
  name: AirSign API Api-docs API
  slug: airsign-api-api-docs-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/airsign-com-au/plans/airsign-com-au-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airsign-com-au-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/airsign-com-au/rules/airsign-com-au-rules.yml
  title: ''
  type: Spectral
  url: rules/airsign-com-au-rules.yml
- group: design
  href: https://artifacts.apis.io/airsign-com-au/json-ld/airsign-com-au-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/airsign-com-au-context.jsonld
- group: design
  href: https://artifacts.apis.io/airsign-com-au/vocabulary/airsign-com-au-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/airsign-com-au-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/airsign-com-au/data-model/airsign-com-au-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airsign-com-au-data-model.yml
- group: auth
  href: https://artifacts.apis.io/airsign-com-au/authentication/airsign-com-au-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airsign-com-au-authentication.yml
- group: design
  href: https://artifacts.apis.io/airsign-com-au/errors/airsign-com-au-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airsign-com-au-problem-types.yml
- group: design
  href: https://artifacts.apis.io/airsign-com-au/conformance/airsign-com-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airsign-com-au-conformance.yml
- group: agent
  href: https://artifacts.apis.io/airsign-com-au/llms/airsign-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airsign-com-au-llms.txt
- group: agent
  href: https://artifacts.apis.io/airsign-com-au/well-known/airsign-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airsign-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/airsign-com-au/hosts/airsign-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airsign-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/airsign-com-au/vendors/airsign-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/airsign-com-au-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://airsign.com.au/terms-and-conditions
- group: company
  title: ''
  type: Blog
  url: https://airsign.com.au/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://airsign.com.au/guides/overview
- group: auth
  href: https://artifacts.apis.io/airsign-com-au/security/airsign-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airsign-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://airsign.com.au
- group: docs
  title: ''
  type: Documentation
  url: https://airsign.com.au/api-docs/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://airsign.com.au/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airsign.com.au/privacy
created: '2026-11-23'
description: AirSign provides Australian digital document signing software, enabling businesses and individuals to securely sign contracts, agreements, and forms online with legally valid electronic signatures. The platform offers a RESTful API for integration, customizable workflows, and compliance with Australian e‑signature regulations, supporting a range of industries from finance to real estate.
image: https://airsign.com.au/assets/video/hero-signing-poster.jpg
json_schemas:
- name: CreateSessionFromTemplateRequest
  property_count: 17
  slug: airsign-com-au-create-session-from-template-request
- name: CreateTemplateRequest
  property_count: 9
  slug: airsign-com-au-create-template-request
- name: SessionFromTemplateResponse
  property_count: 22
  slug: airsign-com-au-session-from-template-response
- name: SessionSummary
  property_count: 12
  slug: airsign-com-au-session-summary
- name: Template
  property_count: 9
  slug: airsign-com-au-template
- name: UpdateSessionRequest
  property_count: 6
  slug: airsign-com-au-update-session-request
jsonld:
- class_count: 56
  name: Airsign Com Au Context
  property_count: 133
  slug: airsign-com-au-context
layout: provider
modified: '2026-11-23'
name: AirSign
nav: Providers
network: true
overview: 'AirSign publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API Api-docs API, and 1 more. Tagged areas include Company, E-Signature, Digital Signature, and Australia.


  The AirSign catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AirSign''s developer surface includes authentication, engineering blog, getting-started guide, documentation, pricing, and 15 more developer resources.'
plans:
- name: AirSign Plans Pricing
  plan_count: 4
  slug: airsign-com-au-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: AirSign API Rules
  rule_count: 73
  severity_counts:
    error: 65
    hint: 0
    info: 2
    warn: 6
  slug: airsign-com-au-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.05
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 34.9
    discoverability: 71.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/airsign-com-au/airsign-com-au-2026-12-08T092413.png
security:
- kind: authentication
  name: AirSign Authentication
  slug: airsign-com-au-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AirSign Domain Security
  slug: airsign-com-au-domain-security
  summary_line: TLSv1.3 · DMARC
slug: airsign-com-au
tags:
- Company
- E-Signature
- Digital Signature
- Australia
website: https://airsign.com.au
---
