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
- description: Peruvian Statistical Government Open Data
  name: INEI
  slug: inei
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/inei/hosts/inei-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/inei-hosts.yml
- group: auth
  href: https://artifacts.apis.io/inei/security/inei-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inei-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://iinei.inei.gob.pe/microdatos/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-23'
  detail: Documentation page http://iinei.inei.gob.pe/microdatos/ was unreachable, preventing retrieval of any machine‑readable spec.
  evidence:
  - status: null
    url: http://iinei.inei.gob.pe/microdatos/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Peruvian Statistical Government Open Data
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/inei.png
layout: provider
modified: '2026-05-28'
name: INEI
nav: Providers
network: true
overview: INEI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Government and Public APIs.
random_paper: 21
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.79
      facet: regulatory
      mean: 13.3
      score: 1.4
      weight: 0.15
    base: 4.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.09
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: INEI Domain Security
  slug: inei-domain-security
  summary_line: DNSSEC
slug: inei
tags:
- Government
- Public APIs
website: http://iinei.inei.gob.pe/microdatos/
---
