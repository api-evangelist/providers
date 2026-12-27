---
access_model:
  confidence: high
  label: Paid, sales-onboarded managed service
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://www.gomultiply.com/pricing
  - https://www.gomultiply.com/demo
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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://gomultiply.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gomultiply.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gomultiply.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.getkalos.com
- group: start
  title: ''
  type: SignUp
  url: https://www.gomultiply.com/demo
- group: company
  title: ''
  type: Blog
  url: https://www.gomultiply.com/news
- group: auth
  href: https://artifacts.apis.io/gomultiply/security/gomultiply-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gomultiply-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gomultiply/llms/gomultiply-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gomultiply-llms.txt
- group: commercial
  href: https://artifacts.apis.io/gomultiply/plans/gomultiply-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gomultiply-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gomultiply/rate-limits/gomultiply-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gomultiply-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/gomultiply/privacy/gomultiply-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gomultiply-privacy-policy.yml
coverage:
  checked: '2026-08-12'
  detail: Multiply sells a managed AI paid-media agency engagement, not a developer product — its 17-URL sitemap contains no developer, docs, API, terms or status page, and its one publicly reachable backend, api.getkalos.com, answers its root with the plain-text string "yay response" while 404ing every OpenAPI, GraphQL, MCP and /.well-known/ path.
  evidence:
  - status: 200
    url: https://www.gomultiply.com/llms.txt
  - status: 404
    url: https://www.gomultiply.com/openapi.json
  - status: 404
    url: https://www.gomultiply.com/.well-known/agent-card.json
  - status: 200
    url: https://api.getkalos.com/
  - status: 404
    url: https://api.getkalos.com/openapi.json
  - status: 404
    url: https://api.getkalos.com/graphql
  - status: 404
    url: https://api.getkalos.com/.well-known/agent-card.json
  - status: 200
    url: https://www.gomultiply.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Multiply (gomultiply.com) is an AI-native paid media agency for B2B companies that combines proprietary self-learning advertising AI with human growth strategists. The platform plugs into a customer's sales calls and CRM data to learn why buyers actually convert, then uses 25+ specialized AI agents (customer insights, keyword, creative design, A/B testing, bidding, and attribution) to generate, launch, and continuously optimize hundreds of personalized ad experiments across Google and LinkedIn. Founded by Matt Jayson (formerly Google and Brex) and Ashish Warty (formerly SVP Engineering at HackerOne, Dropbox, and Airship), Multiply emerged from stealth with $9.5M led by Mayfield and reports 300-500% increases in sales meetings booked and pipeline generated for its B2B customers.
image: https://www.gomultiply.com/favicon.png
layout: provider
modified: '2026-08-12'
name: Gomultiply
nav: Providers
network: true
overview: 'Gomultiply is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Marketing, Artificial Intelligence, and B2B.


  Gomultiply''s developer surface includes pricing, signup flow, engineering blog, and 8 more developer resources.'
plans:
- name: Gomultiply Plans Pricing
  plan_count: 3
  slug: gomultiply-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Gomultiply Rate Limits
  slug: gomultiply-rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 17.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gomultiply/gomultiply-2026-07-25T220030.png
security:
- kind: domain-security
  name: Gomultiply Domain Security
  slug: gomultiply-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gomultiply
tags:
- Company
- Advertising
- Marketing
- Artificial Intelligence
- B2B
- Paid Media
- Agency
- MarTech
- LinkedIn Ads
- Google Ads
website: https://gomultiply.com
---
