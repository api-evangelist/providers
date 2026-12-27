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
  href: https://artifacts.apis.io/the-ankler/plans/the-ankler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-ankler-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/the-ankler/llms/the-ankler-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-ankler-llms.txt
- group: other
  href: https://artifacts.apis.io/the-ankler/hosts/the-ankler-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-ankler-hosts.yml
- group: auth
  href: https://artifacts.apis.io/the-ankler/security/the-ankler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-ankler-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theankler.com
- group: commercial
  title: ''
  type: Pricing
  url: https://theankler.com/subscribe/
- group: start
  title: ''
  type: SignUp
  url: https://theankler.com/subscribe/
- group: operate
  title: ''
  type: Support
  url: https://theankler.com/frequently-asked-questions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theankler.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theankler.com/terms-of-service/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-ankler/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@The-Ankler
- group: company
  title: ''
  type: BlogRSS
  url: https://theankler.com/feed/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://theankler.com/privacy-policy/
coverage:
  checked: '2026-12-24'
  detail: theankler.com is a WordPress-hosted subscription newsletter site whose llms.txt, sitemap and footer list only editorial, subscription and legal pages; there is no developer portal, API documentation or published contract, and the only API-shaped surface is WordPress's default /wp-json/ discovery index, not a developer program.
  evidence:
  - status: 200
    url: https://theankler.com/llms.txt
  - status: 200
    url: https://theankler.com/wp-json/
  - status: 404
    url: https://theankler.com/openapi.json
  - status: 200
    url: https://theankler.com/subscribe/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: The Ankler (Ankler Media) is a subscription media company covering the business of Hollywood and the intersection of entertainment, media and technology, founded by reporter Richard Rushfield in 2017 and led by CEO and editor-in-chief Janice Min. It publishes newsletters such as The Wakeup, Series Business, Prestige Junkie, Dealmakers and Reel AI, plus podcasts, video and events, sold as free, standalone and Total Access reader subscriptions. It does not run a public developer program or publish an API.
image: https://theankler.com/wp-content/uploads/2026/04/Ankler-2026-logo_wordmark-BLACK_Ankler-A-lockup-scaled.png
layout: provider
modified: '2026-12-24'
name: The Ankler
nav: Providers
network: true
overview: 'The Ankler is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Newsletters, Entertainment, and Journalism.


  The Ankler''s developer surface includes pricing, signup flow, support, YouTube channel, and 10 more developer resources.'
plans:
- name: The Ankler Plans Pricing
  plan_count: 7
  slug: the-ankler-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: The Ankler Rate Limits
  slug: the-ankler-rate-limits
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 18.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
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
  name: The Ankler Domain Security
  slug: the-ankler-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-ankler
tags:
- Company
- Media
- Newsletters
- Entertainment
- Journalism
- Subscription
- Hollywood
website: https://theankler.com
---
