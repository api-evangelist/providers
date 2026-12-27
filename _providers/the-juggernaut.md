---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server for The Juggernaut merchandise store, advertised in the store llms.txt and UCP profile and operated by Shopify under the Universal Commerce Protocol. Agents can se
  name: The Juggernaut Store MCP
  slug: store-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/the-juggernaut/plans/the-juggernaut-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-juggernaut-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/the-juggernaut/llms/the-juggernaut-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-juggernaut-llms.txt
- group: agent
  href: https://artifacts.apis.io/the-juggernaut/well-known/the-juggernaut-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-juggernaut-well-known.yml
- group: other
  href: https://artifacts.apis.io/the-juggernaut/hosts/the-juggernaut-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-juggernaut-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-juggernaut/vendors/the-juggernaut-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-juggernaut-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-juggernaut/security/the-juggernaut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-juggernaut-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thejuggernaut.com/
- group: company
  title: ''
  type: About
  url: https://www.thejuggernaut.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.thejuggernaut.com/latest
- group: company
  title: ''
  type: BlogRSS
  url: https://www.thejuggernaut.com/feed
- group: company
  title: ''
  type: Newsroom
  url: https://www.thejuggernaut.com/category/news
- group: company
  title: ''
  type: Newsletter
  url: https://www.thejuggernaut.com/newsletter
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thejuggernaut.com/subscribe
- group: start
  title: ''
  type: SignUp
  url: https://www.thejuggernaut.com/subscribe
- group: start
  title: ''
  type: Login
  url: https://www.thejuggernaut.com/login
- group: operate
  title: ''
  type: HelpCenter
  url: https://juggernaut.zendesk.com/hc/en-us
- group: operate
  title: ''
  type: Contact
  url: https://www.thejuggernaut.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thejuggernaut.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thejuggernaut.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thejuggernaut
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/bethejuggernaut
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/_thejuggernaut/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCP6qX7Ukp7M84bFJMHDuO-Q
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.thejuggernaut.com/privacy
created: '2026-12-24'
description: The Juggernaut is a Y Combinator-backed media tech company and community that publishes in-depth, well-reported journalism about South Asia and the South Asian diaspora, covering politics, culture, business, tech, film and food, with a free Sunday newsletter, reader subscriptions and events. It publishes no developer API; its machine-readable surfaces are an RSS feed and a Shopify-hosted merchandise store.
image: https://www.thejuggernaut.com/static/juggernaut_wordmark_preview.png
layout: provider
mcp_servers:
- description: Remote MCP server at shop.thejuggernaut.com; 14 tools listed.
  name: The Juggernaut Store MCP (Universal Commerce Protocol)
  slug: universal-commerce
modified: '2026-12-24'
name: The Juggernaut
nav: Providers
network: true
overview: 'The Juggernaut is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, News, Journalism, and South Asia.


  The Juggernaut''s developer surface includes engineering blog, pricing, signup flow, YouTube channel, and 20 more developer resources.'
plans:
- name: The Juggernaut Plans Pricing
  plan_count: 3
  slug: the-juggernaut-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 21.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.31
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 76.7
    operational_transparency: 0.0
  provenance:
    mcp: platform-generated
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
  name: The Juggernaut Domain Security
  slug: the-juggernaut-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-juggernaut
tags:
- Company
- Media
- News
- Journalism
- South Asia
- Publishing
- Subscription
- Newsletters
website: https://www.thejuggernaut.com/
---
