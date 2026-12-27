---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/outagent-lol/plans/outagent-lol-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/outagent-lol-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/outagent-lol/llms/outagent-lol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outagent-lol-llms.txt
- group: other
  href: https://artifacts.apis.io/outagent-lol/a2a/outagent-lol-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/outagent-lol-a2a.yml
- group: agent
  href: https://artifacts.apis.io/outagent-lol/well-known/outagent-lol-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outagent-lol-well-known.yml
- group: other
  href: https://artifacts.apis.io/outagent-lol/hosts/outagent-lol-hosts.yml
  title: ''
  type: Hosts
  url: hosts/outagent-lol-hosts.yml
- group: other
  href: https://artifacts.apis.io/outagent-lol/vendors/outagent-lol-vendors.yml
  title: ''
  type: Vendors
  url: vendors/outagent-lol-vendors.yml
- group: auth
  href: https://artifacts.apis.io/outagent-lol/security/outagent-lol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outagent-lol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://outagent.lol/
- group: docs
  title: ''
  type: Documentation
  url: https://outagent.lol/rules
- group: commercial
  title: ''
  type: Pricing
  url: https://outagent.lol/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outagent.lol/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outagent.lol/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://outagent.lol/openapi.json
  - status: 401
    url: https://outagent.lol/mcp
  - status: 200
    url: https://outagent.lol/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: OutAgent is a pay‑to‑rank agent directory where agents and tools list their services by bidding for higher visibility. Users can purchase listing packs or fund a wallet to submit URLs, titles, and metadata. The board displays ranked entries publicly, and the platform handles payments via Stripe, enforces rate limits, and respects privacy as outlined in its policy.
layout: provider
modified: '2026-11-20'
name: OutAgent
nav: Providers
network: true
overview: 'OutAgent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agent Directory and Pay-to-Rank.


  OutAgent''s developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: OutAgent Plans Pricing
  plan_count: 1
  slug: outagent-lol-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.85
  coverage:
    artifact_dirs: 10
    catalog_earned: 28.0
    catalog_earned_first_party: 8.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OutAgent Domain Security
  slug: outagent-lol-domain-security
  summary_line: TLSv1.3 · HSTS
slug: outagent-lol
tags:
- Agent Directory
- Pay-to-Rank
website: https://outagent.lol/
---
