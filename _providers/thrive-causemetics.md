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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://thrivecausemetics.com/blogs/blog.atom
- group: company
  title: ''
  type: Website
  url: https://thrivecausemetics.com
- group: company
  title: ''
  type: Blog
  url: https://thrivecausemetics.com/blogs/blog
- group: operate
  title: ''
  type: Support
  url: https://help.thrivecausemetics.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.thrivecausemetics.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thrivecausemetics.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thrivecausemetics.com/pages/terms-of-use
- group: auth
  href: https://artifacts.apis.io/thrive-causemetics/security/thrive-causemetics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thrive-causemetics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/thrive-causemetics/terms/thrive-causemetics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thrive-causemetics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thrive-causemetics/privacy/thrive-causemetics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thrive-causemetics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thrive-causemetics/eligibility/thrive-causemetics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thrive-causemetics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thrive-causemetics/ai-preferences/thrive-causemetics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thrive-causemetics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thrive-causemetics/data-license/thrive-causemetics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thrive-causemetics-data-license.yml
created: '2026-07-17'
description: Thrive Causemetics is a direct-to-consumer, cause-driven beauty brand selling cosmetics (makeup) under the Thrive Causemetics label and skincare under its Bigger Than Beauty Skincare line. The company operates a Shopify-based e-commerce storefront with a loyalty/rewards program, subscriptions, and referral offers, and donates products and funds to charitable partners with every purchase. It was surfaced as a portfolio company of Trinity Ventures and added to the API Evangelist network. As of this enrichment pass Thrive Causemetics publishes no public developer program, API documentation, or machine discovery surface; this profile captures its public web identity and domain-security posture.
image: https://thrivecausemetics.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Thrive Causemetics
nav: Providers
network: true
overview: 'Thrive Causemetics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Beauty, Cosmetics, and Skincare.


  Thrive Causemetics'' developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.66
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thrive-causemetics/thrive-causemetics-2026-09-02T163639.png
security:
- kind: domain-security
  name: Thrive Causemetics Domain Security
  slug: thrive-causemetics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thrive-causemetics
tags:
- Company
- Consumer
- Beauty
- Cosmetics
- Skincare
- E-Commerce
- Direct to Consumer
- Retail
website: https://thrivecausemetics.com
---
