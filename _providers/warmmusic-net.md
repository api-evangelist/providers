---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 2
  name: WARM (World Airplay Radio Monitor) Agentic Access
  operation_count: 39
  slug: warmmusic-net-agentic-access
  summary_line: 39 operations · 14 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'Your API agreements: monitoring tokens, expiry per song, renewal.'
  name: WARM (World Airplay Radio Monitor) Agreements API
  slug: warmmusic-net-agreements-api
- description: Plays per station for your account, and WARM’s weekly airplay chart.
  name: WARM (World Airplay Radio Monitor) Analytics API
  slug: warmmusic-net-analytics-api
- description: Exchange your WARM email and password for a bearer token.
  name: WARM (World Airplay Radio Monitor) Auth API
  slug: warmmusic-net-auth-api
- description: WARM’s weekly airplay chart and station ranking.
  name: WARM (World Airplay Radio Monitor) Charts API
  slug: warmmusic-net-charts-api
- description: 'The same events as a feed with a cursor, kept 30 days: catch up after downtime, reconcile, or poll instead of webhooks.'
  name: WARM (World Airplay Radio Monitor) Events API
  slug: warmmusic-net-events-api
- description: 'The songs your account monitors: add, remove, and the state of their history search.'
  name: WARM (World Airplay Radio Monitor) Monitors API
  slug: warmmusic-net-monitors-api
- description: Every detected play of your songs, one row each or grouped.
  name: WARM (World Airplay Radio Monitor) Plays API
  slug: warmmusic-net-plays-api
- description: The stations WARM monitors.
  name: WARM (World Airplay Radio Monitor) Radio Stations API
  slug: warmmusic-net-radio-stations-api
- description: The same plays as a CSV file, directly or through a short-lived download link.
  name: WARM (World Airplay Radio Monitor) Reports API
  slug: warmmusic-net-reports-api
- description: Find a recording in the catalogue, and read or correct a monitored song’s metadata.
  name: WARM (World Airplay Radio Monitor) Songs API
  slug: warmmusic-net-songs-api
- description: Push each new play of your songs to your server, signed. Register, test, rotate the secret, read the delivery log.
  name: WARM (World Airplay Radio Monitor) Webhooks API
  slug: warmmusic-net-webhooks-api
artifact_total: 27
asyncapis:
- description: ''
  name: Warmmusic Net Webhooks
  slug: warmmusic-net-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/warmmusic-net/agentic-access/warmmusic-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/warmmusic-net-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/warmmusic-net/plans/warmmusic-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/warmmusic-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/warmmusic-net/rules/warmmusic-net-rules.yml
  title: ''
  type: Spectral
  url: rules/warmmusic-net-rules.yml
- group: design
  href: https://artifacts.apis.io/warmmusic-net/json-ld/warmmusic-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/warmmusic-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/warmmusic-net/vocabulary/warmmusic-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/warmmusic-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/warmmusic-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/warmmusic-net/asyncapi/warmmusic-net-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/warmmusic-net-webhooks.yml
- group: design
  href: https://artifacts.apis.io/warmmusic-net/data-model/warmmusic-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/warmmusic-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/warmmusic-net/conventions/warmmusic-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/warmmusic-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/warmmusic-net/conventions/warmmusic-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/warmmusic-net-conventions.yml
- group: auth
  href: https://artifacts.apis.io/warmmusic-net/authentication/warmmusic-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/warmmusic-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/warmmusic-net/errors/warmmusic-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/warmmusic-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/warmmusic-net/conformance/warmmusic-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/warmmusic-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/warmmusic-net/llms/warmmusic-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/warmmusic-net-llms.txt
- group: other
  href: https://artifacts.apis.io/warmmusic-net/hosts/warmmusic-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/warmmusic-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/warmmusic-net/vendors/warmmusic-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/warmmusic-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://warmmusic.net/terms-and-conditions/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.warmmusic.net/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://warmmusic.net/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/warmmusic-net/security/warmmusic-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warmmusic-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://warmmusic.net
- group: docs
  title: ''
  type: Documentation
  url: https://public-api.warmmusic.net/api
- group: docs
  title: ''
  type: APIReference
  url: https://public-api.warmmusic.net/api
- group: commercial
  title: ''
  type: Pricing
  url: https://warmmusic.net/radio-airplay-api/
created: '2026-12-10'
description: WARM (World Airplay Radio Monitor) provides real‑time radio airplay monitoring across more than 21,000 stations in over 160 countries. Musicians, record labels and managers can track when and how often their songs are played, view detailed reports, and access a free 30‑day trial for up to five songs. The service offers searchable data, geographic insights and historical trends to help industry professionals understand audience reach and optimize promotion strategies.
image: https://warmmusic.net/media/628b86-open-graph-home.jpg
json_schemas:
- name: MonitoredSongDto
  property_count: 9
  slug: warmmusic-net-monitored-song-dto
- name: PlaysDto
  property_count: 14
  slug: warmmusic-net-plays-dto
- name: PlaysGroupedDto
  property_count: 7
  slug: warmmusic-net-plays-grouped-dto
- name: RadioStationDto
  property_count: 18
  slug: warmmusic-net-radio-station-dto
- name: RenewedMonitorDto
  property_count: 7
  slug: warmmusic-net-renewed-monitor-dto
- name: SongsDto
  property_count: 12
  slug: warmmusic-net-songs-dto
jsonld:
- class_count: 19
  name: Warmmusic Net Context
  property_count: 72
  slug: warmmusic-net-context
layout: provider
modified: '2026-12-10'
name: WARM (World Airplay Radio Monitor)
nav: Providers
network: true
overview: 'WARM (World Airplay Radio Monitor) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agreements API, Analytics API, Auth API, and 8 more. Tagged areas include Music, Radio, Analytics, Monitoring, and Media.


  The WARM (World Airplay Radio Monitor) catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  WARM (World Airplay Radio Monitor)''s developer surface includes authentication, signup flow, documentation, API reference, pricing, and 19 more developer resources.'
plans:
- name: WARM (World Airplay Radio Monitor) Plans Pricing
  plan_count: 2
  slug: warmmusic-net-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: WARM (World Airplay Radio Monitor) API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 6
  slug: warmmusic-net-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.16
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 29.7
    discoverability: 71.4
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WARM (World Airplay Radio Monitor) Authentication
  slug: warmmusic-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: WARM (World Airplay Radio Monitor) Domain Security
  slug: warmmusic-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: warmmusic-net-create-and-test-webhook
  slug: warmmusic-net-create-and-test-webhook
  url: https://artifacts.apis.io/warmmusic-net/skills/warmmusic-net-create-and-test-webhook.md
- name: warmmusic-net-monitor-song
  slug: warmmusic-net-monitor-song
  url: https://artifacts.apis.io/warmmusic-net/skills/warmmusic-net-monitor-song.md
- name: warmmusic-net-renew-monitored-song
  slug: warmmusic-net-renew-monitored-song
  url: https://artifacts.apis.io/warmmusic-net/skills/warmmusic-net-renew-monitored-song.md
slug: warmmusic-net
tags:
- Music
- Radio
- Analytics
- Monitoring
- Media
website: https://warmmusic.net
---
