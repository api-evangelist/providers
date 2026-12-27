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
- group: agent
  href: https://artifacts.apis.io/mytinycrew-com/llms/mytinycrew-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mytinycrew-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mytinycrew-com/hosts/mytinycrew-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mytinycrew-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mytinycrew-com/vendors/mytinycrew-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mytinycrew-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mytinycrew.com/terms
- group: operate
  title: ''
  type: Support
  url: https://mytinycrew.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mytinycrew.com/privacy
- group: auth
  href: https://artifacts.apis.io/mytinycrew-com/security/mytinycrew-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mytinycrew-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mytinycrew.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://mytinycrew.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://mytinycrew.com/sign-in
coverage:
  checked: '2026-11-19'
  detail: The provider's website does not expose any machine‑readable API specification despite describing AI‑powered agents.
  evidence:
  - status: 200
    url: https://mytinycrew.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: MyTinyCrew provides AI-powered agents that help small businesses automate tasks such as finding customers, writing quotes, following up on leads, and managing invoices. Users can start for €10 a month with no technical skills required, accessing ready-made agents that handle everyday business workflows, saving time and effort.
layout: provider
modified: '2026-11-19'
name: MyTinyCrew
nav: Providers
network: true
overview: 'MyTinyCrew is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents and Small Business Tools.


  MyTinyCrew''s developer surface includes support, getting-started guide, signup flow, and 7 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.5
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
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
  name: MyTinyCrew Domain Security
  slug: mytinycrew-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mytinycrew-com
tags:
- AI Agents
- Small Business Tools
website: https://mytinycrew.com/
---
