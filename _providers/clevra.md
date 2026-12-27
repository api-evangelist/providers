---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: Clevra provides AI field service software with features like scheduling, invoicing, and AI business assistant. Documentation is available at https://clevra.ai/ but no public OpenAPI spec was found.
  name: Clevra API
  slug: clevra-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/clevra/plans/clevra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clevra-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/clevra/hosts/clevra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clevra-hosts.yml
- group: auth
  href: https://artifacts.apis.io/clevra/security/clevra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clevra-domain-security.yml
coverage:
  checked: '2026-11-29'
  detail: Documentation pages are JavaScript-rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://clevra.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Clevra appears in the API Evangelist harvest as a stub entry with no publicly verifiable website. Attempts to resolve clevra.com redirect to a domain‑for‑sale page, indicating the company does not currently host an official site. No documentation, developer portal, or other corporate pages were found, and no authoritative information about its products or services could be located. Consequently, the profile remains minimal pending future discovery of a legitimate online presence.
layout: provider
modified: '2026-11-29'
name: Clevra
nav: Providers
network: true
overview: Clevra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Data, and Integration.
plans:
- name: Clevra Plans Pricing
  plan_count: 4
  slug: clevra-plans-pricing
random_paper: 37
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.79
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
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
security:
- kind: domain-security
  name: Clevra Domain Security
  slug: clevra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clevra
tags:
- Company
- Technology
- Data
- Integration
---
