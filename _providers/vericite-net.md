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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/vericite-net/plans/vericite-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vericite-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/vericite-net/llms/vericite-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vericite-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/vericite-net/well-known/vericite-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vericite-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/vericite-net/hosts/vericite-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vericite-net-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vericite-net/security/vericite-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vericite-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vericite.net/
- group: commercial
  title: ''
  type: Pricing
  url: https://vericite.net/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vericite.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vericite.net/privacy
coverage:
  checked: '2026-11-28'
  detail: API reference endpoint returns HTTP 410, and no public documentation or machine‑readable contract is available.
  evidence:
  - status: 410
    url: https://vericite.net/api
  reason: tenant-only
  state: none
created: '2026-11-27'
description: VeriCite provides grounded legal research and compiled legal rules, leveraging primary opinions, statutes, and case law to deliver inspectable rule cards and automated citation checks. The platform offers interactive rule creation, pricing plans, and integrates public legal data sources such as Free Law Project and CourtListener, aiming to enhance legal drafting and research with transparent, step‑by‑step rule logic.
layout: provider
modified: '2026-11-27'
name: VeriCite
nav: Providers
network: true
overview: 'VeriCite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Research, Primary Law, and Compiled Rules.


  VeriCite''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: VeriCite Plans Pricing
  plan_count: 4
  slug: vericite-net-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 12.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VeriCite Domain Security
  slug: vericite-net-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: vericite-net
tags:
- Legal Research
- Primary Law
- Compiled Rules
website: https://vericite.net/
---
