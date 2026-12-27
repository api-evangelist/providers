---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/stock-unlock/plans/stock-unlock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stock-unlock-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/stock-unlock/llms/stock-unlock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stock-unlock-llms.txt
- group: other
  href: https://artifacts.apis.io/stock-unlock/hosts/stock-unlock-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stock-unlock-hosts.yml
- group: build
  href: https://artifacts.apis.io/stock-unlock/integrations/stock-unlock-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stock-unlock-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stock-unlock/vendors/stock-unlock-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stock-unlock-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stock-unlock/security/stock-unlock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stock-unlock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stockunlock.com/
- group: company
  title: ''
  type: Blog
  url: https://stockunlock.com/investing/
- group: commercial
  title: ''
  type: Pricing
  url: https://stockunlock.com/pricing
- group: start
  title: ''
  type: Login
  url: https://stockunlock.com/login
- group: start
  title: ''
  type: SignUp
  url: https://stockunlock.com/createAccount
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stockunlock.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stockunlock.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stockunlock
- group: company
  title: ''
  type: About
  url: https://stockunlock.com/our-story.html
- group: build
  title: ''
  type: Integrations
  url: https://stockunlock.com/integrations.html
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/stock-unlock/id6751420754
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.hippofluff.stonks_mobile
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://stockunlock.com/privacy
coverage:
  checked: '2026-12-23'
  detail: Stock Unlock is a consumer investment-research web and mobile app; its llms.txt, site navigation and footer describe product pages only, and the only API host seen (api.stockunlock.com, an AWS API Gateway answering "Missing Authentication Token") is an undocumented app backend with no developer docs or onboarding.
  evidence:
  - status: 200
    url: https://stockunlock.com/llms.txt
  - status: 200
    url: https://stockunlock.com/
  - status: 403
    url: https://api.stockunlock.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Stock Unlock (Stock Unlock Inc.) is a Y Combinator (W22) and Goodwater Capital backed investment research platform for self-directed investors, offering proprietary Stock Scores, a stock and ETF screener, DCF valuation calculator, dividend analysis, metric alerts and a portfolio tracker that syncs brokerage accounts read-only via SnapTrade, on the web and iOS/Android apps. It publishes an llms.txt for AI assistants but no public developer API.
image: https://public-static-website-content.s3.us-east-2.amazonaws.com/unferlImage.png
layout: provider
modified: '2026-12-23'
name: Stock Unlock
nav: Providers
network: true
overview: 'Stock Unlock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investing, Stock Research, Portfolio Tracking, and Financial Data.


  Stock Unlock''s developer surface includes engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Stock Unlock Plans Pricing
  plan_count: 3
  slug: stock-unlock-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 18.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stock Unlock Domain Security
  slug: stock-unlock-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: stock-unlock
tags:
- Company
- Investing
- Stock Research
- Portfolio Tracking
- Financial Data
- Fintech
- Consumer
website: https://stockunlock.com/
---
