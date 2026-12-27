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
- group: auth
  href: https://artifacts.apis.io/smalls/security/smalls-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smalls-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/smalls/llms/smalls-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smalls-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.smalls.com/
- group: company
  title: ''
  type: Blog
  url: https://www.smalls.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.smalls.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.smalls.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smalls.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smalls.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/smalls
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/smalls_stock/
- group: commercial
  href: https://artifacts.apis.io/smalls/terms/smalls-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smalls-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smalls/privacy/smalls-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smalls-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smalls/eligibility/smalls-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smalls-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/smalls/ai-preferences/smalls-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/smalls-ai-preferences.yml
created: '2026-08-02'
description: 'Smalls is a New York City based direct-to-consumer pet food company founded in 2017 by Matt Michaelson and Calvin Bohn, selling gently cooked human-grade fresh cat food, freeze-dried raw and treats on a personalized monthly subscription that customers build through an onboarding quiz at smalls.com, shipped nationwide and, since 2023, also sold into brick-and-mortar retail and wholesale. The company had raised roughly $34 million as of March 2023 — including a $9M Series A round announced in 2020 and a $19M Series B closed in mid-2022 — from investors including Left Lane Capital, Founder Collective, Digitalis Ventures and R/GA Ventures, and its shares trade on the Forge Global secondary market. Smalls runs its own Remix storefront on Netlify backed by a Contentful CMS rather than a hosted commerce platform, and publishes no first-party developer program: contract discovery in August 2026 found no OpenAPI, Swagger, GraphQL endpoint, MCP server, A2A agent card, llms.txt or /.well-known
  documents on any smalls.com host, and no GitHub organization or public client library.'
image: https://www.smalls.com/apple-touch-icon.png
layout: provider
modified: '2026-08-02'
name: Smalls
nav: Providers
network: true
overview: 'Smalls is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pet Care, Pet Food, E-Commerce, and Direct to Consumer.


  Smalls'' developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.76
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smalls/smalls-2026-09-02T155903.png
security:
- kind: domain-security
  name: Smalls Domain Security
  slug: smalls-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smalls
tags:
- Company
- Pet Care
- Pet Food
- E-Commerce
- Direct to Consumer
- Subscription
- Consumer Packaged Goods
- Food and Beverage
- Retail
website: https://www.smalls.com/
---
