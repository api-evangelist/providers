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
    dynamic_client_registration: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/screenhero/security/screenhero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenhero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slack.com/features/huddles
created: '2026-07-17'
description: Screenhero was a Y Combinator (W13) startup that built interactive screen sharing with voice and video, letting remote users share and control any application together. It was acquired by Slack in January 2015; the six-person team joined Slack and the standalone Screenhero product was discontinued, with its screen-sharing, voice, and video capabilities folded into Slack (today surfaced as Slack Huddles). The screenhero.com domain now 301-redirects to slack.com/features/huddles. No independent Screenhero developer portal, API, or SDK exists; this record is retained as a historical a16z portfolio-company lead in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/screenhero.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.slack.com over HTTP.
  name: Screenhero MCP Server
  slug: screenhero
modified: '2026-07-21'
name: Screenhero
nav: Providers
network: true
overview: Screenhero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Screen Sharing, Video Conferencing, Collaboration, and Remote Work.
random_paper: 30
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 5.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.41
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/screenhero/screenhero-2026-09-02T154606.png
security:
- kind: domain-security
  name: Screenhero Domain Security
  slug: screenhero-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: screenhero
tags:
- Company
- Screen Sharing
- Video Conferencing
- Collaboration
- Remote Work
- Acquired
- Y Combinator
website: https://slack.com/features/huddles
---
