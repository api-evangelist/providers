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
    mcp_server: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.goldbelly.com/feed/
- group: auth
  href: https://artifacts.apis.io/goldbely/security/goldbely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goldbely-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/goldbely/llms/goldbely-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goldbely-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.goldbelly.com
- group: company
  title: ''
  type: Blog
  url: https://blog.goldbelly.com
- group: operate
  title: ''
  type: Support
  url: https://help.goldbelly.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Goldbely
- group: start
  title: ''
  type: SignUp
  url: https://sellers.goldbelly.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goldbelly.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goldbelly.com/privacy-and-security
- group: commercial
  href: https://artifacts.apis.io/goldbely/terms/goldbely-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goldbely-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goldbely/privacy/goldbely-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goldbely-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goldbely/eligibility/goldbely-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goldbely-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/goldbely/ai-preferences/goldbely-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/goldbely-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/goldbely/data-license/goldbely-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goldbely-data-license.yml
created: '2026-07-17'
description: Goldbelly is a curated online marketplace for gourmet food and mail-order culinary gifts, shipping iconic meals, desserts, regional specialties, and artisanal products from renowned restaurants, bakeries, and celebrity chefs across the United States directly to consumers' doors. The platform partners with thousands of local and legendary food makers to make hard-to-get regional foods available nationwide, and operates a merchant program ("Sell on Goldbelly") plus corporate and subscription gifting. Goldbelly is a consumer e-commerce brand with no publicly documented developer API; this profile captures its public web, merchant, and corporate identity. It was surfaced as a portfolio company of a16z and added to the API Evangelist network.
image: https://img.goldbelly.com/consumer/homepage/facebook-share-home.png?fit=crop&w=1200&h=630
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.goldbelly.com over HTTP.
  name: Goldbelly MCP Server
  slug: goldbely
modified: '2026-10-06'
name: Goldbelly
nav: Providers
network: true
overview: 'Goldbelly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, E-Commerce, Marketplace, and Gourmet Food.


  Goldbelly''s developer surface includes engineering blog, support, signup flow, and 12 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 15.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Goldbelly Domain Security
  slug: goldbely-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: goldbely
tags:
- Company
- Food and Beverage
- E-Commerce
- Marketplace
- Gourmet Food
- Gifting
- Food Delivery
- Consumer
website: https://www.goldbelly.com
---
