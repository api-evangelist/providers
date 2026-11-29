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
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Screen order information using AI to detect frauds
  name: FraudLabs Pro
  slug: fraudlabs-pro
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/fraudlabs-pro/security/fraudlabs-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fraudlabs-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fraudlabspro.com/developer/api/screen-order
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Screen order information using AI to detect frauds
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fraudlabs-pro.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fraudlabspro.com over HTTP.
  name: FraudLabs Pro MCP Server
  slug: fraudlabs-pro
modified: '2026-05-28'
name: FraudLabs Pro
nav: Providers
network: true
overview: FraudLabs Pro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security and Public APIs.
random_paper: 4
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.64
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.5
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 4.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fraudlabs-pro/fraudlabs-pro-2026-06-20T181511.png
security:
- kind: domain-security
  name: FraudLabs Pro Domain Security
  slug: fraudlabs-pro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fraudlabs-pro
tags:
- Security
- Public APIs
website: https://www.fraudlabspro.com/developer/api/screen-order
---
