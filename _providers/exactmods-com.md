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
  href: https://artifacts.apis.io/exactmods-com/hosts/exactmods-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exactmods-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/exactmods-com/vendors/exactmods-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exactmods-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://exactmods.com/guides
- group: auth
  href: https://artifacts.apis.io/exactmods-com/security/exactmods-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exactmods-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exactmods.com/
coverage:
  checked: '2026-11-07'
  detail: The provider's documentation pages (e.g., https://exactmods.com/guides) contain only human‑readable HTML with no published OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec.
  evidence:
  - status: 200
    url: https://exactmods.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: ExactMods provides a curated marketplace for verified parts and upgrades for a wide range of radio‑controlled (RC) models. By aggregating fit‑ment data from manufacturers, community sources, and trusted retailers, the platform helps hobbyists quickly find compatible replacements, aftermarket options, and performance upgrades. The site features detailed model guides, browsing by vehicle type, and a match‑my‑mod tool that cross‑references user‑owned RC models with available parts, ensuring reliable fit and reducing the guesswork of aftermarket purchases.
image: https://mod-match-maker.lovable.app/og-image.jpg
layout: provider
modified: '2026-11-07'
name: ExactMods
nav: Providers
network: true
overview: 'ExactMods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, rc, Marketplace, Parts, and Upgrades.


  ExactMods'' developer surface includes documentation and 4 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.71
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: ExactMods Domain Security
  slug: exactmods-com-domain-security
  summary_line: no transport/DNS hardening detected
slug: exactmods-com
tags:
- Company
- rc
- Marketplace
- Parts
- Upgrades
website: https://exactmods.com/
---
