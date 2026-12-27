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
- description: GraphQL endpoint providing schema for Colorescience data.
  name: GraphQL API
  slug: graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/colorescience/llms/colorescience-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/colorescience-llms.txt
- group: agent
  href: https://artifacts.apis.io/colorescience/well-known/colorescience-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/colorescience-well-known.yml
- group: other
  href: https://artifacts.apis.io/colorescience/hosts/colorescience-hosts.yml
  title: ''
  type: Hosts
  url: hosts/colorescience-hosts.yml
- group: other
  href: https://artifacts.apis.io/colorescience/vendors/colorescience-vendors.yml
  title: ''
  type: Vendors
  url: vendors/colorescience-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.colorescience.com/pages/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.colorescience.com/pages/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.colorescience.com/pages/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.colorescience.com/blogs/blog
- group: auth
  href: https://artifacts.apis.io/colorescience/security/colorescience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/colorescience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.colorescience.com
- group: commercial
  href: https://artifacts.apis.io/colorescience/terms/colorescience-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/colorescience-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/colorescience/privacy/colorescience-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/colorescience-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/colorescience/eligibility/colorescience-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/colorescience-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/colorescience/ai-preferences/colorescience-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/colorescience-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/colorescience/data-license/colorescience-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/colorescience-data-license.yml
created: '2026-10-09'
description: Colorescience is a premium skincare brand specializing in mineral sunscreen and clinical skincare products. Founded in 2006, the company offers a range of SPF formulations, serums, moisturizers, and cosmetics designed for health-conscious consumers. Their mission is to provide dermatologist-recommended, broad-spectrum sun protection while supporting skin health through science-backed ingredients and sustainable practices. The brand operates an e‑commerce site, a professional B2B portal, and provides educational resources for skin health.
image: https://cdn.shopify.com/s/files/1/0251/2184/9419/files/colorescience-logo_1.png?height=628&pad_color=fff&v=1613529315&width=1200
layout: provider
modified: '2026-10-09'
name: Colorescience
nav: Providers
network: true
overview: 'Colorescience is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Skincare, Sunscreen, Cosmetics, Health, and E-Commerce.


  Colorescience''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.59
  coverage:
    artifact_dirs: 14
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
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/colorescience/colorescience-2026-11-03T124902.png
security:
- kind: domain-security
  name: Colorescience Domain Security
  slug: colorescience-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: colorescience
tags:
- Skincare
- Sunscreen
- Cosmetics
- Health
- E-Commerce
website: https://www.colorescience.com
---
