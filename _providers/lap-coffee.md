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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/lap-coffee/security/lap-coffee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lap-coffee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lap.coffee/
- group: operate
  title: ''
  type: Support
  url: https://www.lap.coffee/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.lap.coffee/app-faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lap.coffee/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lap.coffee/privacy-policy
- group: other
  title: ''
  type: Imprint
  url: https://www.lap.coffee/imprint
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/lap
- group: other
  title: ''
  type: MobileApplication
  url: https://apps.apple.com/de/app/lap-everyday-coffee/id6761849725
- group: other
  title: ''
  type: Menu
  url: https://www.lap.coffee/menu
- group: other
  title: ''
  type: Sustainability
  url: https://www.lap.coffee/sustainability
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/lapcoffee_/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lap-coffee/
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@lap.coffee
- group: agent
  href: https://artifacts.apis.io/lap-coffee/llms/lap-coffee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lap-coffee-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lap-coffee/terms/lap-coffee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lap-coffee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lap-coffee/privacy/lap-coffee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lap-coffee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lap-coffee/eligibility/lap-coffee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lap-coffee-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lap-coffee/ai-preferences/lap-coffee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lap-coffee-ai-preferences.yml
created: '2026-07-17'
description: 'LAP Coffee (Life Among People) is a Berlin-founded specialty coffee retail chain operated by Micro Retail Technologies MRT GmbH. It opened its first store in Berlin Mitte in August 2023 and has grown to a network of neighbourhood cafes across Berlin, with further locations and openings in Cologne, Frankfurt, Munich and Hamburg. LAP serves locally roasted specialty coffee at everyday prices from small, high-throughput stores, and runs a consumer mobile app (LAP: Everyday Coffee) for pre-ordering, in-store pickup, a stamps and rewards loyalty program, gifting and referrals, replacing an earlier Apple/Google Wallet stamp pass. LAP is backed by HV Capital. As of this enrichment pass LAP publishes no public developer program, API, SDK or developer documentation; its technology surface is the consumer app, the order.lap.coffee deep-link service and a Webflow marketing site.'
image: https://cdn.prod.website-files.com/6486f424f96e22d43c4d3612/678d004bf7f2025c6ec5e0ac_LAP%20Coffee%20Dynamic%2019.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lap.coffee over HTTP.
  name: LAP Coffee MCP Server
  slug: lap-coffee
modified: '2026-07-19'
name: LAP Coffee
nav: Providers
network: true
overview: 'LAP Coffee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Coffee, Retail, and Food and Beverage.


  LAP Coffee''s developer surface includes support and 18 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 12.1
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/lap-coffee/lap-coffee-2026-07-25T224531.png
security:
- kind: domain-security
  name: LAP Coffee Domain Security
  slug: lap-coffee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lap-coffee
tags:
- Company
- Consumer
- Coffee
- Retail
- Food and Beverage
- Hospitality
- Loyalty
- Mobile App
- Germany
website: https://www.lap.coffee/
---
