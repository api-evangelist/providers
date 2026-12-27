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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/supergut/llms/supergut-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supergut-llms.txt
- group: agent
  href: https://artifacts.apis.io/supergut/well-known/supergut-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supergut-well-known.yml
- group: other
  href: https://artifacts.apis.io/supergut/hosts/supergut-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/supergut-hosts.yml
- group: other
  href: https://artifacts.apis.io/supergut/vendors/supergut-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/supergut-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://supergut.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://supergut.com/a/account/login
- group: auth
  href: https://artifacts.apis.io/supergut/security/supergut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supergut-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supergut.com
coverage:
  checked: '2026-12-22'
  detail: Supergut provides health supplements and has no public API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://supergut.com
  reason: not-a-software-company
  state: none
created: '2026-12-22'
description: Supergut is a health‑focused e‑commerce brand offering daily fiber, prebiotic, and GLP‑1 supporting supplements. Their product line includes foundational fiber blends, GLP‑1 daily support formulas, and prebiotic bars designed to improve gut health, regularity, and metabolic balance. The company emphasizes natural ingredients, clinician endorsement, and offers subscription plans for ongoing gut‑health maintenance.
image: http://supergut.com/cdn/shop/files/supergut-logo_30fcf943-4e11-4479-867a-0530d773ae44.svg?v=1778086735
layout: provider
modified: '2026-12-22'
name: Supergut
nav: Providers
network: true
overview: Supergut is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Supplements, Gut Health, and E-Commerce.
random_paper: 15
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 7.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Supergut Domain Security
  slug: supergut-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: supergut
tags:
- Company
- Health
- Supplements
- Gut Health
- E-Commerce
website: https://supergut.com
---
