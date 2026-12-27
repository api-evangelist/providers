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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/raisekit-co/plans/raisekit-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/raisekit-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/raisekit-co/llms/raisekit-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raisekit-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/raisekit-co/well-known/raisekit-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raisekit-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/raisekit-co/hosts/raisekit-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/raisekit-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/raisekit-co/vendors/raisekit-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/raisekit-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://raisekit.co/terms
- group: operate
  title: ''
  type: Support
  url: https://raisekit.co/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://raisekit.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://raisekit.co/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://raisekit.co/changelog
- group: company
  title: ''
  type: Blog
  url: https://raisekit.co/blog
- group: auth
  href: https://artifacts.apis.io/raisekit-co/security/raisekit-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raisekit-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://raisekit.co/
coverage:
  checked: '2026-11-22'
  detail: The developer portal at https://raisekit.co/developers returns a placeholder page with no machine‑readable OpenAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://raisekit.co/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: RaiseKit provides a fundraising CRM platform for web3 founders, leveraging AI agents to help organize investor outreach, track conversations, and manage pitch materials. The service includes a Mac app, AI-driven insights, and tools for daily VC digests and funding round monitoring.
image: https://raisekit.co/opengraph-image?130a1c548414c109
layout: provider
modified: '2026-11-22'
name: RaiseKit
nav: Providers
network: true
overview: 'RaiseKit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fundraising, CRM, Web3, Venture Capital, and Artificial Intelligence.


  RaiseKit''s developer surface includes support, pricing, changelog, engineering blog, and 9 more developer resources.'
plans:
- name: RaiseKit Plans Pricing
  plan_count: 2
  slug: raisekit-co-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RaiseKit Domain Security
  slug: raisekit-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: raisekit-co
tags:
- Fundraising
- CRM
- Web3
- Venture Capital
- Artificial Intelligence
- Mac App
- Directory
website: https://raisekit.co/
---
