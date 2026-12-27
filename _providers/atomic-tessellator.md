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
- description: API surface not publicly documented; no machine-readable spec found.
  name: Atomic Tessellator API
  slug: atomic-tessellator-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/atomic-tessellator/hosts/atomic-tessellator-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atomic-tessellator-hosts.yml
- group: other
  href: https://artifacts.apis.io/atomic-tessellator/vendors/atomic-tessellator-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atomic-tessellator-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atomictessellator.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://atomictessellator.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AtomicTessellator
- group: auth
  href: https://artifacts.apis.io/atomic-tessellator/security/atomic-tessellator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomic-tessellator-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atomictessellator.com/
- group: auth
  href: https://artifacts.apis.io/atomic-tessellator/security/atomic-tessellator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomic-tessellator-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atomictessellator.com/
- group: other
  href: https://artifacts.apis.io/atomic-tessellator/privacy/atomic-tessellator-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atomic-tessellator-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: No machine-readable API spec found after probing known hosts.
  evidence:
  - status: 404
    url: https://api.atomictessellator.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: 'Atomic Tessellator is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by crane-venture-partners) and added to the network as a stub for full-pipeline profiling.'
image: https://atomictessellator.com/_nuxt/screenshot800.C7GtA1nS.png
layout: provider
modified: '2026-10-29'
name: Atomic Tessellator
nav: Providers
network: true
overview: Atomic Tessellator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 4
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.64
  coverage:
    artifact_dirs: 10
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
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atomic-tessellator/atomic-tessellator-2026-11-03T121253.png
security:
- kind: domain-security
  name: Atomic Tessellator Domain Security
  slug: atomic-tessellator-domain-security
  summary_line: TLSv1.3 · DMARC
slug: atomic-tessellator
tags:
- Company
website: https://atomictessellator.com/
---
