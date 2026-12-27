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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/metafy/security/metafy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/metafy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/metafy/security/metafy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/metafy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/metafy/security/metafy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metafy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metafy.gg/
- group: auth
  href: https://artifacts.apis.io/metafy/well-known/metafy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/metafy-security.txt
- group: agent
  href: https://artifacts.apis.io/metafy/well-known/metafy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metafy-well-known.yml
created: '2026-07-17'
description: Metafy is a consumer marketplace for gaming coaching and mentorship, connecting players with expert coaches and professional gamers for personalized one-on-one lessons, VOD reviews, and guides across popular competitive titles. Metafy operates a consumer web platform at metafy.gg and, as of this enrichment pass, publishes no public developer API, developer portal, or API documentation; the only machine-discoverable surface found was an RFC 9116 /.well-known/security.txt security contact. Surfaced as a portfolio company of dcm-ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/metafy.png
layout: provider
modified: '2026-07-20'
name: Metafy
nav: Providers
network: true
overview: Metafy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Gaming, Coaching, and Esports.
random_paper: 6
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 6.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.13
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metafy/metafy-2026-08-07T172643.png
security:
- kind: domain-security
  name: Metafy Domain Security
  slug: metafy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Metafy Vulnerability Disclosure
  slug: metafy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: metafy
tags:
- Company
- Consumer
- Gaming
- Coaching
- Esports
- Marketplace
- Mentorship
website: https://metafy.gg/
---
