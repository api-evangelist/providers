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
- description: IntelinAir does not publish a public API specification.
  name: IntelinAir API
  slug: intelinair-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/intelinair/well-known/intelinair-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intelinair-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.intelinair.com/
- group: other
  href: https://artifacts.apis.io/intelinair/hosts/intelinair-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intelinair-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intelinair.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intelinair.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/intelinair
- group: auth
  href: https://artifacts.apis.io/intelinair/security/intelinair-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/intelinair-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/intelinair/security/intelinair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intelinair-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.intelinair.com/
coverage:
  checked: '2026-12-04'
  detail: Attempted to fetch OpenAPI spec at https://api.intelinair.com/openapi.json but host returned no response.
  evidence:
  - status: unreachable
    url: https://api.intelinair.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: 'Intelinair is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://www.intelinair.com/wp-content/uploads/2023/04/intelinair-home-page-hero.webp
layout: provider
modified: '2026-12-04'
name: IntelinAir
nav: Providers
network: true
overview: IntelinAir is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Aerial Imagery, Crop Analytics, Nitrogen Management, and Field Scouting.
random_paper: 31
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 10.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intelinair/intelinair-2026-12-08T220902.png
security:
- kind: domain-security
  name: IntelinAir Domain Security
  slug: intelinair-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: IntelinAir Trust Center
  slug: intelinair-trust-center
  summary_line: SOC 2
slug: intelinair
tags:
- Aerial Imagery
- Crop Analytics
- Nitrogen Management
- Field Scouting
website: https://www.intelinair.com/
---
