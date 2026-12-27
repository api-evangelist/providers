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
  band: human-only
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/battleface/llms/battleface-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/battleface-llms.txt
- group: other
  href: https://artifacts.apis.io/battleface/hosts/battleface-hosts.yml
  title: ''
  type: Hosts
  url: hosts/battleface-hosts.yml
- group: other
  href: https://artifacts.apis.io/battleface/vendors/battleface-vendors.yml
  title: ''
  type: Vendors
  url: vendors/battleface-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.battleface.com/en-us/media/
- group: auth
  href: https://artifacts.apis.io/battleface/security/battleface-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/battleface-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.battleface.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.battleface.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.battleface.com
- group: docs
  title: ''
  type: APIReference
  url: https://developers.battleface.com
- group: company
  title: ''
  type: Blog
  url: https://www.battleface.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.battleface.com/en-us/benefits/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.battleface.com/en-us/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.battleface.com/en-us/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/battleface/terms/battleface-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/battleface-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/battleface/privacy/battleface-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/battleface-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/battleface/eligibility/battleface-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/battleface-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/battleface/ai-preferences/battleface-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/battleface-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/battleface/data-license/battleface-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/battleface-data-license.yml
coverage:
  checked: '2026-09-27'
  detail: Developer portal at https://developers.battleface.com is a Postman-hosted site that renders documentation via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://developers.battleface.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Battleface provides travel insurance and assistance services for adventurers and everyday travelers worldwide. Founded in the UK, it has expanded to the US, Canada, Australia and beyond, offering single‑trip, multi‑trip and annual plans with 24/7 support, medical evacuation, baggage protection and more. The company emphasizes digital claims, a partner network, and a mission to make travel insurance simple and reliable for customers across the globe.
image: https://www.battleface.com/wp-content/uploads/2024/07/travel-insurance-built-just-for-you.jpg
layout: provider
modified: '2026-09-27'
name: Battleface
nav: Providers
network: true
overview: 'Battleface is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Insurance, Adventure, Digital Claims, and Global.


  Battleface''s developer surface includes documentation, API reference, engineering blog, pricing, and 14 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 19.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.19
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 18.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/battleface/battleface-2026-10-11T101624.png
security:
- kind: domain-security
  name: Battleface Domain Security
  slug: battleface-domain-security
  summary_line: TLSv1.3 · DMARC
slug: battleface
tags:
- Travel
- Insurance
- Adventure
- Digital Claims
- Global
website: https://www.battleface.com
---
