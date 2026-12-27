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
- description: GraphQL API for Cocokind storefront
  name: Cocokind GraphQL API
  slug: cocokind-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cocokind/llms/cocokind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cocokind-llms.txt
- group: agent
  href: https://artifacts.apis.io/cocokind/well-known/cocokind-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cocokind-well-known.yml
- group: other
  href: https://artifacts.apis.io/cocokind/hosts/cocokind-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cocokind-hosts.yml
- group: other
  href: https://artifacts.apis.io/cocokind/vendors/cocokind-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cocokind-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cocokind.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cocokind.com/pages/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cocokind.com/blogs/news/price-increases-for-select-products
- group: company
  title: ''
  type: Newsroom
  url: https://www.cocokind.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://www.cocokind.com/account/login
- group: auth
  href: https://artifacts.apis.io/cocokind/security/cocokind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cocokind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cocokind.com
- group: commercial
  href: https://artifacts.apis.io/cocokind/terms/cocokind-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cocokind-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cocokind/privacy/cocokind-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cocokind-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cocokind/eligibility/cocokind-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cocokind-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cocokind/ai-preferences/cocokind-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cocokind-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cocokind/data-license/cocokind-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cocokind-data-license.yml
created: '2026-10-09'
description: 'Cocokind is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: http://www.cocokind.com/cdn/shop/files/cocokind_share_642bcbf5-237a-4f4b-9bf6-f402b5b0057e.jpg?v=1630050637
layout: provider
modified: '2026-10-09'
name: Cocokind
nav: Providers
network: true
overview: 'Cocokind is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sensitive Skin and Beauty Products.


  Cocokind''s developer surface includes pricing and 15 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.11
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cocokind/cocokind-2026-11-03T124719.png
security:
- kind: domain-security
  name: Cocokind Domain Security
  slug: cocokind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cocokind
tags:
- Sensitive Skin
- Beauty Products
website: https://www.cocokind.com
---
