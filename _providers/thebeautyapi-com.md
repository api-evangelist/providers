---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Search skincare and makeup products, retrieve ingredient lists in label order, and lookup by UPC/EAN.
  name: The Beauty API
  slug: the-beauty-api
- baseURL: https://api.thebeautyapi.com
  baseurl_source: declared
  description: 'Normalized skincare & cosmetics data: the full product catalogue and ingredient dictionary with dermatological safety data, in exact on-label order. GET /health reports the release and size of the cat'
  name: The Beauty API API
  slug: the-beauty-api-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/thebeautyapi-com/plans/thebeautyapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thebeautyapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thebeautyapi-com/rules/thebeautyapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/thebeautyapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/thebeautyapi-com/vocabulary/thebeautyapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thebeautyapi-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/thebeautyapi-com/changelog/thebeautyapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thebeautyapi-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/thebeautyapi-com/errors/thebeautyapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thebeautyapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thebeautyapi-com/conformance/thebeautyapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thebeautyapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thebeautyapi-com/llms/thebeautyapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thebeautyapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/thebeautyapi-com/hosts/thebeautyapi-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thebeautyapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thebeautyapi-com/vendors/thebeautyapi-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thebeautyapi-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://thebeautyapi.com/changelog
- group: auth
  href: https://artifacts.apis.io/thebeautyapi-com/security/thebeautyapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thebeautyapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thebeautyapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://thebeautyapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.thebeautyapi.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thebeautyapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thebeautyapi.com/privacy
created: '2026-12-23'
description: The Beauty API provides a searchable database of skincare and makeup products, offering ingredient lists in label order, brand and product details, and barcode lookup via UPC/EAN. It serves developers with a REST API keyed by an API key, featuring a seven‑day free trial and paid plans starting at $40 per month, with 10,000 calls included. The service includes over 420,000 products, 28,000 brands, and 26,000 ingredients, updated regularly as of December 2026.
image: https://thebeautyapi.com/og-image.png
layout: provider
modified: '2026-12-23'
name: The Beauty API
nav: Providers
network: true
overview: 'The Beauty API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Beauty, Skincare, and Makeup.


  The The Beauty API catalog on APIs.io includes 1 Spectral governance ruleset.


  The Beauty API''s developer surface includes changelog, documentation, API reference, and 13 more developer resources.'
plans:
- name: The Beauty API Plans Pricing
  plan_count: 2
  slug: thebeautyapi-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: The Beauty API API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 1
  slug: thebeautyapi-com-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.13
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 28.6
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: The Beauty API Domain Security
  slug: thebeautyapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thebeautyapi-com
tags:
- Company
- Beauty
- Skincare
- Makeup
website: https://thebeautyapi.com
---
