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
api_count: 1
apis:
- description: IP/domain/URL reputation
  name: Phisherman
  slug: phisherman
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/phisherman/hosts/phisherman-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phisherman-hosts.yml
- group: build
  href: https://artifacts.apis.io/phisherman/packages/phisherman-packages.yml
  title: ''
  type: SDKs
  url: packages/phisherman-packages.yml
- group: build
  href: https://artifacts.apis.io/phisherman/packages/phisherman-packages.yml
  title: ''
  type: Packages
  url: packages/phisherman-packages.yml
- group: auth
  href: https://artifacts.apis.io/phisherman/security/phisherman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phisherman-domain-security.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-20'
  detail: 'Marked dead 2026-12-20: phisherman.gg does not respond and no other company site was found.'
  evidence:
  - status: no response
    url: https://phisherman.gg
  reason: defunct
  state: none
created: '2026-05-28'
description: IP/domain/URL reputation
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/phisherman.png
layout: provider
modified: '2026-05-28'
name: Phisherman
nav: Providers
network: true
overview: Phisherman is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Anti Malware and Public APIs.
random_paper: 31
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 15.1
      score: 1.9
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.4
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Phisherman Domain Security
  slug: phisherman-domain-security
  summary_line: no transport/DNS hardening detected
slug: phisherman
tags:
- Anti Malware
- Public APIs
website: https://phisherman.gg/
---
