---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    consent_identity: signal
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/boards/security/boards-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boards-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.boards.com/
- group: company
  title: ''
  type: Blog
  url: https://www.boards.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.boards.so/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://app.boards.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://boards.onelink.me/0fu0/home
- group: start
  title: ''
  type: Login
  url: https://boards.onelink.me/0fu0/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boards.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boards.com/privacy
- group: commercial
  href: https://artifacts.apis.io/boards/terms/boards-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boards-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boards/privacy/boards-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boards-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boards/eligibility/boards-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boards-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boards/ai-preferences/boards-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boards-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boards/data-license/boards-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boards-data-license.yml
created: '2026-07-17'
description: Boards is a mobile-first collaboration and duplication platform for network marketing and direct sales teams. It lets leaders turn what works for them into a simple, repeatable system that new team members can follow, sharing content, training, and workflows so a business can scale beyond its founder. The product centers on team alignment, faster onboarding of new members, and giving distributors a single place with everything they need to succeed, alongside a Success Academy for training and a brand and referral program. Boards is backed by Bessemer Venture Partners. It publishes no public API, developer portal, or SDKs; its surface is a consumer web and mobile app.
image: https://static.wixstatic.com/media/b17a8e_2378b409375446ae9013da01e9db7260~mv2.jpg/v1/fill/w_2400,h_1260,al_c/b17a8e_2378b409375446ae9013da01e9db7260~mv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.boards.com over HTTP.
  name: Boards MCP Server
  slug: boards
modified: '2026-07-18'
name: Boards
nav: Providers
network: true
overview: 'Boards is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Network Marketing, Direct Sales, and Collaboration.


  Boards'' developer surface includes engineering blog, support, pricing, signup flow, and 10 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.93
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
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/boards/boards-2026-07-25T203523.png
security:
- kind: domain-security
  name: Boards Domain Security
  slug: boards-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: boards
tags:
- Company
- Consumer
- Network Marketing
- Direct Sales
- Collaboration
- Team Enablement
- Mobile App
- Software-as-a-Service
website: https://www.boards.com/
---
