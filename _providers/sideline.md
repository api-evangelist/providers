---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sideline/plans/sideline-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sideline-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/sideline/security/sideline-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sideline-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/sideline/llms/sideline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sideline-llms.txt
- group: auth
  href: https://artifacts.apis.io/sideline/well-known/sideline-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sideline-security.txt
- group: agent
  href: https://artifacts.apis.io/sideline/well-known/sideline-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sideline-well-known.yml
- group: other
  href: https://artifacts.apis.io/sideline/hosts/sideline-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sideline-hosts.yml
- group: build
  href: https://artifacts.apis.io/sideline/integrations/sideline-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sideline-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/sideline/security/sideline-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sideline-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sideline/security/sideline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sideline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sideli.ne
- group: operate
  title: ''
  type: Support
  url: https://sideli.ne/support
- group: operate
  title: ''
  type: FAQ
  url: https://sideli.ne/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sideli.ne/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sideli.ne/privacy
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/GNzceqrS5a
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sideli.ne/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://sideli.ne/privacy
- group: other
  title: ''
  type: AgeAssurance
  url: https://sideli.ne/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://sideli.ne/community-guidelines
coverage:
  checked: '2026-12-23'
  detail: Sideline is a consumer sports app from Third Half, Inc. whose site (sitemap and llms.txt) lists only home, FAQ, support and legal pages, with no developer docs, API reference or contract on sideli.ne or api.sideli.ne.
  evidence:
  - status: 200
    url: https://sideli.ne/
  - status: 200
    url: https://sideli.ne/llms.txt
  - status: 200
    url: https://sideli.ne/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Sideline is a free, ad-free live sports app for iPhone, iPad and Android built by Third Half, Inc. in Brooklyn, NY, offering real-time scores, play-by-play, schedules, standings, fan community chat and a multiview mode that puts several live games on one screen, covering the NFL, NBA, WNBA, Unrivaled, Premier League, UEFA Champions League, MLS, NWSL, Ligue 1 and FA Cup. It is a consumer app and publishes no public developer API; it consumes YouTube API Services to show video content in the app.
image: https://sideli.ne/apple-touch-icon.png
layout: provider
modified: '2026-12-23'
name: Sideline
nav: Providers
network: true
overview: 'Sideline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include NBA, NFL, Game Replay, Sports, and Live Scores.


  Sideline''s developer surface includes support, FAQ, and 17 more developer resources.'
plans:
- name: Sideline Plans Pricing
  plan_count: 1
  slug: sideline-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Sideline Rate Limits
  slug: sideline-rate-limits
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sideline Domain Security
  slug: sideline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sideline Vulnerability Disclosure
  slug: sideline-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sideline
tags:
- NBA
- NFL
- Game Replay
- Sports
- Live Scores
- Mobile App
- Consumer
website: https://sideli.ne
---
