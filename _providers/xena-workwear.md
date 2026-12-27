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
- description: GraphQL API providing access to Xena Workwear product and store data.
  name: Xena Workwear GraphQL API
  slug: xena-workwear-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/xena-workwear/llms/xena-workwear-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xena-workwear-llms.txt
- group: agent
  href: https://artifacts.apis.io/xena-workwear/well-known/xena-workwear-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xena-workwear-well-known.yml
- group: other
  href: https://artifacts.apis.io/xena-workwear/hosts/xena-workwear-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xena-workwear-hosts.yml
- group: other
  href: https://artifacts.apis.io/xena-workwear/vendors/xena-workwear-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xena-workwear-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xenaworkwear.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xenaworkwear.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://xenaworkwear.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/xena-workwear/security/xena-workwear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xena-workwear-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xenaworkwear.com
- group: company
  title: ''
  type: Blog
  url: https://xenaworkwear.com/blogs/blog
- group: operate
  title: ''
  type: Support
  url: https://xenaworkwear.com/pages/contact-us
- group: commercial
  href: https://artifacts.apis.io/xena-workwear/terms/xena-workwear-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xena-workwear-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xena-workwear/privacy/xena-workwear-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xena-workwear-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xena-workwear/eligibility/xena-workwear-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xena-workwear-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/xena-workwear/ai-preferences/xena-workwear-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/xena-workwear-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/xena-workwear/data-license/xena-workwear-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xena-workwear-data-license.yml
created: '2026-10-12'
description: Xena Workwear designs and sells safety footwear and work apparel specifically for women. Their product line includes steel‑toe boots, slip‑resistant shoes, and rugged workwear, emphasizing comfort, durability, and style. The company operates an online store, provides a blog with industry news, and offers a store locator for physical retail partners. Founded with backing from Starting Line VC, Xena Workwear aims to fill a niche in women‑focused occupational footwear.
image: https://xenaworkwear.com/assets/logo.png
layout: provider
modified: '2026-10-12'
name: Xena Workwear
nav: Providers
network: true
overview: 'Xena Workwear is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Footwear, Women, Safety, and E-Commerce.


  Xena Workwear''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.62
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/xena-workwear/xena-workwear-2026-11-03T150303.png
security:
- kind: domain-security
  name: Xena Workwear Domain Security
  slug: xena-workwear-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xena-workwear
tags:
- Company
- Footwear
- Women
- Safety
- E-Commerce
website: https://xenaworkwear.com
---
