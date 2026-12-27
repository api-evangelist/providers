---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: true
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
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/ripl/rate-limits/ripl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ripl-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ripl.com/blog-feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.ripl.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ripl.com/features-and-price
- group: company
  title: ''
  type: Blog
  url: https://www.ripl.com/blog
- group: operate
  title: ''
  type: Support
  url: http://help.ripl.com/support/home
- group: operate
  title: ''
  type: HelpCenter
  url: http://help.ripl.com/support/home
- group: start
  title: ''
  type: SignUp
  url: https://app.ripl.com/login?a=firstRun
- group: start
  title: ''
  type: Login
  url: https://app.ripl.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ripl.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ripl.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/ripl/mcp/ripl-mcp.yml
  title: Ripl (Wix Site MCP)
  type: MCPServer
  url: mcp/ripl-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ripl/llms/ripl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ripl-llms.txt
- group: auth
  href: https://artifacts.apis.io/ripl/security/ripl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ripl-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.ripl.com/support/solutions/16000060995
- group: commercial
  href: https://artifacts.apis.io/ripl/plans/ripl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ripl-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/ripl/terms/ripl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ripl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ripl/privacy/ripl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ripl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ripl/eligibility/ripl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ripl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ripl/ai-preferences/ripl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ripl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ripl/data-license/ripl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ripl-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Ripl ships a consumer/SMB social-posting app and no developer program at all — ripl.com/api and ripl.com/developers are 404, the Freshdesk help center has no API, webhook or integration section, and api.ripl.com is a private Rails/Heroku backend whose root 301s to the marketing site and which 404s every spec, docs and /.well-known path; the only machine-readable surface on the domain is the generic Wix Site MCP server Wix mounts at /_api/mcp for every site it hosts.
  evidence:
  - status: 404
    url: https://www.ripl.com/api
  - status: 404
    url: https://www.ripl.com/developers
  - status: 404
    url: https://api.ripl.com/openapi.json
  - status: 301
    url: https://api.ripl.com/
  - status: 400
    url: https://www.ripl.com/.well-known/agent-card.json
  - status: 200
    url: https://www.ripl.com/_api/mcp
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Ripl is a social media marketing platform for small businesses, helping owners create, schedule, and publish engaging content across Instagram, Facebook, TikTok, YouTube, and other channels from customizable, industry-specific templates. It bundles branded post design, stock media, royalty-free music, scheduling, multi-account management, team collaboration, and an AI caption writer so restaurants, retailers, real estate agents, nonprofits, and other small businesses can maintain a consistent, professional online presence without a dedicated marketing team. Ripl is a Techstars portfolio company. Its public website (ripl.com) is built on Wix and exposes no first-party developer API; the app at app.ripl.com is the primary consumer product.
image: https://static.wixstatic.com/ficons/d8d800_48a04f46042747328480b7d817dc73f2~mv2.ico
layout: provider
mcp_servers:
- description: Remote MCP server at www.ripl.com over HTTP; 10 tools listed.
  name: Ripl (Wix Site MCP)
  slug: ripl-wix-site
modified: '2026-10-06'
name: Ripl
nav: Providers
network: true
overview: 'Ripl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media Marketing, Small Business, Content Scheduling, and Marketing.


  Ripl''s developer surface includes pricing, engineering blog, support, signup flow, getting-started guide, and 16 more developer resources.'
plans:
- name: Ripl Plans Pricing
  plan_count: 2
  slug: ripl-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Ripl Rate Limits
  slug: ripl-rate-limits
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 21.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.21
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 20.2
  provenance:
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/ripl/ripl-2026-09-02T153845.png
security:
- kind: domain-security
  name: Ripl Domain Security
  slug: ripl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ripl
tags:
- Company
- Social Media Marketing
- Small Business
- Content Scheduling
- Marketing
- Software-as-a-Service
- Social Media Management
- Scheduling
website: https://www.ripl.com/
---
