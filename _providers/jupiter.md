---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/jupiter/plans/jupiter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jupiter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jupiter/changelog/jupiter-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jupiter-changelog.yml
- group: agent
  href: https://artifacts.apis.io/jupiter/llms/jupiter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jupiter-llms.txt
- group: agent
  href: https://artifacts.apis.io/jupiter/llms/jupiter-cpgmarketing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jupiter-cpgmarketing-llms.txt
- group: other
  href: https://artifacts.apis.io/jupiter/hosts/jupiter-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jupiter-hosts.yml
- group: build
  href: https://artifacts.apis.io/jupiter/integrations/jupiter-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/jupiter-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jupiter/vendors/jupiter-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jupiter-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.jupiter.co/
- group: auth
  href: https://artifacts.apis.io/jupiter/security/jupiter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jupiter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jupiter.co
- group: company
  title: ''
  type: Blog
  url: https://www.jupiter.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jupiter.co/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jupiter.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jupiter.co/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cpgmarketing.ai/changelog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eatwithjupiter/
created: '2026-12-17'
description: 'Jupiter (Talar, Inc. DBA Jupiter; Y Combinator S19, founded 2019) runs creator-led commerce for US food and beverage CPG brands: creator campaigns with vetted recipe creators and Sponsored Ingredients that place a brand''s product in shoppable recipes, with Instacart cart adds attributed back to the creator. Its AI marketing platform for CPG brands (cpgmarketing.ai) covers food influencer discovery, campaign management, UGC content review, share-of-voice tracking and influencer marketing analytics. No public developer API or API documentation was found on its sites.'
image: https://www.jupiter.co/og-image.png?v=4
layout: provider
modified: '2026-12-17'
name: Jupiter
nav: Providers
network: true
overview: 'Jupiter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Influencer Marketing, Creator Economy, Consumer Packaged Goods, and Food and Beverage.


  Jupiter''s developer surface includes changelog, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Jupiter Plans Pricing
  plan_count: 1
  slug: jupiter-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Jupiter Rate Limits
  slug: jupiter-rate-limits
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 16.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.78
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jupiter Domain Security
  slug: jupiter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jupiter
tags:
- Company
- Influencer Marketing
- Creator Economy
- Consumer Packaged Goods
- Food and Beverage
- Marketing Analytics
- Retail Media
- Y Combinator
website: https://www.jupiter.co
---
