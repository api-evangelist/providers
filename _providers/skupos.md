---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.skupos.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.pdiessentials.com/ — a different registrable domain (skupos.com -> pdiessentials.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: auth
  href: https://artifacts.apis.io/skupos/security/skupos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skupos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skupos.com/
- group: operate
  title: ''
  type: Support
  url: https://help.skupos.com/en/
- group: start
  title: ''
  type: Login
  url: https://go.skupos.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pdiessentials.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pdiessentials.com/skupos-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pdiessentials.com/skupos-privacy/
- group: company
  title: ''
  type: Partners
  url: https://www.pdiessentials.com/partners
- group: operate
  title: ''
  type: Contact
  url: https://www.pdiessentials.com/contact
- group: commercial
  href: https://artifacts.apis.io/skupos/terms/skupos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skupos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skupos/eligibility/skupos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skupos-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/skupos/ai-preferences/skupos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/skupos-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/skupos/data-license/skupos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skupos-data-license.yml
created: '2026-07-17'
description: Skupos is a retail technology platform for the convenience store industry that connects independent c-store retailers, distributors, and consumer brands through a single data network. Its SaaS platform delivers scan-data automation, back-office and financial management, tobacco scan-data incentives, digital loyalty and funded promotions, and GasBuddy integration. Founded in 2016 and backed by Insight Partners, Skupos was acquired by PDI Technologies in 2023 and now operates as part of the PDI Essentials product suite. Skupos runs an authenticated production API at api.skupos.com but publishes no public API specification, developer portal, or client SDKs.
image: https://www.pdiessentials.com/_astro/logo-essentials.Rgnh57UP_ZhMMfU.webp
layout: provider
modified: '2026-07-21'
name: Skupos
nav: Providers
network: true
overview: 'Skupos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail Technology, Convenience Stores, Scan Data, and Loyalty.


  Skupos'' developer surface includes support, pricing, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skupos/skupos-2026-09-02T155749.png
security:
- kind: domain-security
  name: Skupos Domain Security
  slug: skupos-domain-security
  summary_line: TLSv1.3 · DMARC
slug: skupos
tags:
- Company
- Retail Technology
- Convenience Stores
- Scan Data
- Loyalty
- Point-of-Sale
- Software-as-a-Service
- Consumer Packaged Goods
website: https://www.skupos.com/
---
