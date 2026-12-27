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
- group: agent
  href: https://artifacts.apis.io/status/llms/status-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/status-llms.txt
- group: other
  href: https://artifacts.apis.io/status/hosts/status-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/status-hosts.yml
- group: other
  href: https://artifacts.apis.io/status/vendors/status-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/status-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.statusai.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://www.statusai.com/help/getting-started/choosing-a-fandom
- group: auth
  href: https://artifacts.apis.io/status/security/status-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/status-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.statusai.com/
- group: operate
  title: ''
  type: Support
  url: https://www.statusai.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.statusai.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.statusai.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.statusai.com/legal/terms
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/thestatusai
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/QC7acvV4At
coverage:
  checked: '2026-12-23'
  detail: Status is a consumer fanfiction roleplay mobile game (WishRoll Inc.); its site, llms.txt, sitemap and help center document only the iOS/Android app and Status Plus subscription, and api.statusai.com does not resolve in DNS.
  evidence:
  - status: 200
    url: https://www.statusai.com/
  - status: 200
    url: https://www.statusai.com/llms.txt
  - status: 200
    url: https://www.statusai.com/sitemap.xml
  - status: 200
    url: https://www.statusai.com/help
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Status (Status AI, operated by WishRoll Inc., a Y Combinator company) is a consumer mobile fanfiction roleplay game billed as ''sims but social media'': players pick or create AI-driven characters across fandoms, post to a Twitter-like timeline, DM AI characters and join multiplayer scenarios. It ships iOS and Android apps with a Status Plus subscription; it publishes no public developer API.'
image: https://www.statusai.com/socialcard.png
layout: provider
modified: '2026-12-23'
name: Status
nav: Providers
network: true
overview: 'Status is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Gaming, Artificial Intelligence, and Social Media.


  Status'' developer surface includes getting-started guide, support, engineering blog, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 12.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.75
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Status Domain Security
  slug: status-domain-security
  summary_line: TLSv1.3 · HSTS
slug: status
tags:
- Company
- Consumer
- Gaming
- Artificial Intelligence
- Social Media
- Roleplay
- Mobile App
website: https://www.statusai.com/
---
