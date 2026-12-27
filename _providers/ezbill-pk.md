---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 18.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Unified payment collection API for 1Bill and Raast QR/request‑to‑pay.
  name: EZBILL Payment API
  slug: ezbill-payment-api
- description: EZBILL API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: EZBILL API
  slug: ezbill-pk-api
artifact_total: 6
asyncapis:
- description: ''
  name: Ezbill Pk Webhooks
  slug: ezbill-pk-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/ezbill-pk/plans/ezbill-pk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ezbill-pk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ezbill-pk/rules/ezbill-pk-rules.yml
  title: ''
  type: Spectral
  url: rules/ezbill-pk-rules.yml
- group: design
  href: https://artifacts.apis.io/ezbill-pk/vocabulary/ezbill-pk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ezbill-pk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ezbill-pk/asyncapi/ezbill-pk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ezbill-pk-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ezbill-pk/conformance/ezbill-pk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ezbill-pk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ezbill-pk/llms/ezbill-pk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ezbill-pk-llms.txt
- group: other
  href: https://artifacts.apis.io/ezbill-pk/hosts/ezbill-pk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ezbill-pk-hosts.yml
- group: other
  href: https://artifacts.apis.io/ezbill-pk/vendors/ezbill-pk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ezbill-pk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ezbill.pk/terms/
- group: auth
  title: ''
  type: Security
  url: https://ezbill.pk/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ezbill.pk/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://ezbill.pk/pricing/
- group: company
  title: ''
  type: Blog
  url: https://ezbill.pk/blog/
- group: auth
  href: https://artifacts.apis.io/ezbill-pk/security/ezbill-pk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezbill-pk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ezbill.pk
- group: docs
  title: ''
  type: Documentation
  url: https://ezbill.pk/developers/
coverage:
  checked: '2026-12-10'
  detail: Documentation pages are HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://dev.ezbill.pk/developers/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-09'
description: EZBILL provides Pakistan's lowest‑fee payment gateway, offering a unified REST API that supports 1Bill bill‑collection and Raast QR/request‑to‑pay. The platform includes a sandbox simulator, HMAC‑signed webhooks with retries, role‑based access, and an audit trail. It enables merchants to accept payments via bank apps, ATM, JazzCash, Easypaisa, and QR codes, aiming to beat any competitor's rates.
image: https://ezbill.pk/og.png
layout: provider
modified: '2026-12-09'
name: EZBILL
nav: Providers
network: true
overview: 'EZBILL is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Pakistan, Fintech, and EZBILL.


  The EZBILL catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  EZBILL''s developer surface includes pricing, engineering blog, documentation, and 13 more developer resources.'
plans:
- name: EZBILL Plans Pricing
  plan_count: 8
  slug: ezbill-pk-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: EZBILL API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: ezbill-pk-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    base: 27.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.98
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 17.8
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - pakistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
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
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EZBILL Domain Security
  slug: ezbill-pk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ezbill-pk
tags:
- Payments
- Pakistan
- Fintech
- EZBILL
website: https://ezbill.pk
---
