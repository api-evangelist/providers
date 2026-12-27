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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/nordsynk-se/plans/nordsynk-se-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nordsynk-se-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nordsynk-se/changelog/nordsynk-se-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nordsynk-se-changelog.yml
- group: agent
  href: https://artifacts.apis.io/nordsynk-se/llms/nordsynk-se-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nordsynk-se-llms.txt
- group: other
  href: https://artifacts.apis.io/nordsynk-se/hosts/nordsynk-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nordsynk-se-hosts.yml
- group: other
  href: https://artifacts.apis.io/nordsynk-se/vendors/nordsynk-se-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nordsynk-se-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nordsynk.se/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nordbeam
- group: docs
  title: ''
  type: Documentation
  url: https://nordsynk.se/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://nordsynk.se/changelog
- group: company
  title: ''
  type: Blog
  url: https://nordsynk.se/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://nordsynk.se/guides/accounting-firm-onboarding
- group: auth
  href: https://artifacts.apis.io/nordsynk-se/security/nordsynk-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nordsynk-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nordsynk.se/
- group: commercial
  title: ''
  type: Pricing
  url: https://nordsynk.se/pricing
- group: operate
  title: ''
  type: Support
  url: https://nordsynk.se/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nordsynk.se/privacy
coverage:
  checked: '2026-11-19'
  detail: Documentation pages exist but provide no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 302
    url: https://nordsynk.se/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: 'nordsynk-se is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://nordsynk.se/marketing/creatives/_out/seo-home_v1.png
layout: provider
modified: '2026-11-19'
name: Nordsynk
nav: Providers
network: true
overview: 'Nordsynk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortnox integration and MCP Server.


  Nordsynk''s developer surface includes changelog, documentation, engineering blog, getting-started guide, pricing, support, and 10 more developer resources.'
plans:
- name: Nordsynk Plans Pricing
  plan_count: 3
  slug: nordsynk-se-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 22.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 29.0
    catalog_earned_first_party: 12.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 37.5
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nordsynk Domain Security
  slug: nordsynk-se-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nordsynk-se
tags:
- Fortnox integration
- MCP Server
website: https://nordsynk.se/
---
