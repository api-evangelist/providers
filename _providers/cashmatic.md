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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cashmatic/llms/cashmatic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cashmatic-llms.txt
- group: agent
  href: https://artifacts.apis.io/cashmatic/well-known/cashmatic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cashmatic-well-known.yml
- group: other
  href: https://artifacts.apis.io/cashmatic/hosts/cashmatic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cashmatic-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cashmatic/security/cashmatic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cashmatic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cashmatic.it/
coverage:
  checked: '2026-10-27'
  detail: The provider website returns HTML without any machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://cashmatic.it/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Cashmatic provides automated cash and card payment solutions for point‑of‑sale businesses. Their platform optimizes cash handling, reduces change‑making errors, and enhances transaction security, helping retailers streamline operations and improve customer experience.
image: https://cashmatic.it/wp-content/uploads/2025/12/logo_cashmatic.svg
layout: provider
modified: '2026-10-27'
name: Cashmatic
nav: Providers
network: true
overview: Cashmatic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Retail, Automation, and Point-of-Sale.
random_paper: 21
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.68
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cashmatic/cashmatic-2026-11-03T123442.png
security:
- kind: domain-security
  name: Cashmatic Domain Security
  slug: cashmatic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cashmatic
tags:
- Company
- Payments
- Retail
- Automation
- Point-of-Sale
website: https://cashmatic.it/
---
