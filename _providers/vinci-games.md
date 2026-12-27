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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/vinci-games/hosts/vinci-games-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vinci-games-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vinci-games/security/vinci-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vinci-games-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ruffnauts.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ruffnauts.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ruffnauts.com/blog/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://ruffnauts.com/updates
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@RuffnautsVR
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/ruffnautsvr
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/76188044
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ruffnauts.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://ruffnauts.com/privacy
coverage:
  checked: '2026-12-24'
  detail: Vinci Games is a Meta Quest VR game studio whose only web surface, ruffnauts.com (a Framer site listing just a homepage, updates, privacy and terms in its sitemap), carries no developer docs, API, SDK or spec, and api.ruffnauts.com does not resolve.
  evidence:
  - status: 200
    url: https://ruffnauts.com/
  - status: 200
    url: https://ruffnauts.com/sitemap.xml
  - status: 404
    url: https://ruffnauts.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vinci Games, Inc. (YC S22, San Francisco) is a studio building social multiplayer virtual reality games for Meta Quest. Its first title, Blacktop Hoops, is a multiplayer VR basketball game; its second, Ruffnauts, is a free-to-play multiplayer social creature collection game where players explore planets, catch creatures and battle bosses with friends. The company publishes no public developer API; its web presence is the Ruffnauts game site, which carries game updates, a privacy policy and terms of service.
image: https://framerusercontent.com/assets/xGref0Ln0hZZpNdypX5Evy5Y58A.png
layout: provider
modified: '2026-12-24'
name: Vinci Games
nav: Providers
network: true
overview: 'Vinci Games is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Virtual Reality, Video Games, and Consumer.


  Vinci Games'' developer surface includes engineering blog, YouTube channel, and 9 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.25
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vinci Games Domain Security
  slug: vinci-games-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vinci-games
tags:
- Company
- Gaming
- Virtual Reality
- Video Games
- Consumer
- Multiplayer
- Metaverse
website: https://ruffnauts.com/
---
