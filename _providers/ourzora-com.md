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
- group: other
  href: https://artifacts.apis.io/ourzora-com/hosts/ourzora-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ourzora-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ourzora-com/vendors/ourzora-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ourzora-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://zora.co/settings/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://zora.co/onboarding
- group: auth
  href: https://artifacts.apis.io/ourzora-com/security/ourzora-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ourzora-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ourzora.com/
coverage:
  checked: '2026-10-22'
  detail: Developer docs redirect to a JavaScript‑rendered site with no machine‑readable spec.
  evidence:
  - status: 302
    url: https://zora.co/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-22'
description: 'Zora is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by kindred-ventures) and added to the network as a stub for full-pipeline profiling.'
image: https://zora.co/assets/image/default-og-image.png
layout: provider
modified: '2026-10-22'
name: Zora
nav: Providers
network: true
overview: 'Zora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Zora''s developer surface includes getting-started guide and 5 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 30.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ourzora-com/ourzora-com-2026-11-03T140806.png
security:
- kind: domain-security
  name: Zora Domain Security
  slug: ourzora-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ourzora-com
tags:
- Company
website: https://ourzora.com/
---
