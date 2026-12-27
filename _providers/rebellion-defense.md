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
- group: company
  title: ''
  type: Website
  url: https://rebelliondefense.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rebelliondefense.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/rebellion-defense/security/rebellion-defense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rebellion-defense-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rebellion-defense/well-known/rebellion-defense-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rebellion-defense-well-known.yml
- group: other
  href: https://artifacts.apis.io/rebellion-defense/privacy/rebellion-defense-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rebellion-defense-privacy-policy.yml
created: '2026-07-17'
description: 'Rebellion Defense (rebelliondefense.com) is a defense-technology company building an AI-driven "intelligence shield" for protecting critical infrastructure and military assets — combining multi-band AESA radar sensing (ARGUS/SPECTRUM), AI track-fusion and threat prediction (PRISM), operator alerting and situational awareness (IRIS/STATUS), and effector command-and-control (HADES) on an integrated RBLN-OS platform. Recent public activity includes U.S. Navy contracts and designation as an awardable vendor on the CDAO Tradewinds Solutions Marketplace. The company publishes a marketing site only: as of this enrichment pass no public API, developer portal, SDKs, or machine-readable discovery surface is exposed. Added to the API Evangelist network as an Insight Partners portfolio lead.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rebellion-defense.png
layout: provider
modified: '2026-07-21'
name: Rebellion Defense
nav: Providers
network: true
overview: Rebellion Defense is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Defense, National Security, and Artificial Intelligence.
random_paper: 11
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 13.3
      score: 5.5
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.21
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rebellion-defense/rebellion-defense-2026-09-02T153034.png
security:
- kind: domain-security
  name: Rebellion Defense Domain Security
  slug: rebellion-defense-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rebellion-defense
tags:
- Company
- Government
- Defense
- National Security
- Artificial Intelligence
- Critical Infrastructure
- Radar
website: https://rebelliondefense.com/
---
