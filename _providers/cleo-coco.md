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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API providing access to Cleo+Coco product and content data.
  name: Cleo+Coco GraphQL API
  slug: cleo-coco-graphql-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/cleo-coco/conformance/cleo-coco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cleo-coco-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cleo-coco/llms/cleo-coco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleo-coco-llms.txt
- group: agent
  href: https://artifacts.apis.io/cleo-coco/well-known/cleo-coco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cleo-coco-well-known.yml
- group: other
  href: https://artifacts.apis.io/cleo-coco/hosts/cleo-coco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleo-coco-hosts.yml
- group: other
  href: https://artifacts.apis.io/cleo-coco/vendors/cleo-coco-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cleo-coco-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cleo-coco/security/cleo-coco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleo-coco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleoandcoco.com/
- group: company
  title: ''
  type: Blog
  url: https://cleoandcoco.com/blogs/news
- group: docs
  title: ''
  type: Documentation
  url: https://cleoandcoco.com/pages/our-story
- group: operate
  title: ''
  type: Support
  url: https://cleoandcoco.com/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cleoandcoco.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleoandcoco.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/cleo-coco/terms/cleo-coco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cleo-coco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cleo-coco/privacy/cleo-coco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleo-coco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cleo-coco/eligibility/cleo-coco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cleo-coco-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cleo-coco/ai-preferences/cleo-coco-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cleo-coco-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cleo-coco/data-license/cleo-coco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cleo-coco-data-license.yml
created: '2026-10-08'
description: Cleo+Coco creates next-level clean, high-performance personal care products for every body. Their natural deodorants, body powders, dry hair shampoo, and functional sprays are aluminum‑free, synthetic‑fragrance‑free, and feature five odor‑fighting ingredients. The brand emphasizes safe, effective ingredients, real protection, and confidence, targeting consumers seeking clean, sustainable personal care solutions.
image: http://cleoandcoco.com/cdn/shop/files/C_C_Product-Deail_Balm_Basil-Mint_056fd0f2-b5d0-402b-87b2-d39ffb6d14ed.png?v=1747405081
layout: provider
modified: '2026-10-08'
name: Cleo+Coco
nav: Providers
network: true
overview: 'Cleo+Coco is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Deodorant, Personal Care, Body Powder, Functional Spray, and Clean Beauty.


  Cleo+Coco''s developer surface includes engineering blog, documentation, support, and 14 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 19.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.19
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 19.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cleo-coco/cleo-coco-2026-11-03T124407.png
security:
- kind: domain-security
  name: Cleo+Coco Domain Security
  slug: cleo-coco-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cleo-coco
tags:
- Deodorant
- Personal Care
- Body Powder
- Functional Spray
- Clean Beauty
website: https://cleoandcoco.com/
---
