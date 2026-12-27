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
- group: other
  href: https://artifacts.apis.io/stadium-live/a2a/stadium-live-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/stadium-live-a2a.yml
- group: other
  href: https://artifacts.apis.io/stadium-live/hosts/stadium-live-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stadium-live-hosts.yml
- group: build
  href: https://artifacts.apis.io/stadium-live/integrations/stadium-live-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stadium-live-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stadium-live/vendors/stadium-live-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stadium-live-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.notion.com/guides/notion-api/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://developers.notion.so/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.notion.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/stadium-live/security/stadium-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stadium-live-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stadiumverse.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.notion.so/stadiumliveapp/Terms-of-Use-295fc04b7f0844d3bb9ebde3a3b2b086
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.notion.so/Privacy-Policy-027040c4af6348728af139b7e2eb8ed9
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stadiumlive/
- group: other
  title: ''
  type: X
  url: https://x.com/stadiumliveapp
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/aKFW6f3
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/stadiumliveapp/
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@stadiumliveapp
created: '2026-12-23'
description: Stadium Live, built by Stadium Live Studios, Inc. (Toronto and Seoul), is a free social sports app for the next generation of sports fans. It combines daily free sports predictions made with in-app coins, a LiveTeam fantasy-style game, interactive player and team stats, a fast news feed, and Squads for chatting and competing with friends, wrapped in a gamified social experience on iOS and Android. It is backed by Union Square Ventures. Its website lists no public developer API, documentation or developer portal.
image: https://stadiumverse.com/images/webclip.png
layout: provider
modified: '2026-12-23'
name: Stadium Live
nav: Providers
network: true
overview: 'Stadium Live is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Social, Gaming, and Predictions.


  Stadium Live''s developer surface includes getting-started guide, documentation, API reference, and 13 more developer resources.'
plans:
- name: Stadium Live Plans Pricing
  plan_count: 0
  slug: stadium-live-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Stadium Live Rate Limits
  slug: stadium-live-rate-limits
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stadium Live Domain Security
  slug: stadium-live-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: stadium-live
tags:
- Company
- Sports
- Social
- Gaming
- Predictions
- Fantasy Sports
- Mobile App
- Consumer
website: https://stadiumverse.com/
---
