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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/penfold/plans/penfold-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/penfold-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/penfold/llms/penfold-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/penfold-llms.txt
- group: auth
  href: https://artifacts.apis.io/penfold/well-known/penfold-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/penfold-help-security.txt
- group: agent
  href: https://artifacts.apis.io/penfold/well-known/penfold-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/penfold-well-known.yml
- group: other
  href: https://artifacts.apis.io/penfold/hosts/penfold-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/penfold-hosts.yml
- group: other
  href: https://artifacts.apis.io/penfold/vendors/penfold-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/penfold-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getpenfold.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.getpenfold.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getpenfold.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://getpenfold.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://getpenfold.com/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.getpenfold.com/
- group: auth
  href: https://artifacts.apis.io/penfold/security/penfold-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/penfold-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getpenfold.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://getpenfold.com
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Penfold provides workplace auto‑enrolment pension solutions, helping businesses simplify pension administration and improve employee financial wellbeing. Their platform offers seamless integration, compliance support, and tools for employers to manage contributions, employee enrollment, and reporting, aiming to make pension provision easy and efficient for both small and large organisations.
image: https://cdn.sanity.io/images/7t8law2o/production/dc960e0760be5246f1fe32fa59a4389feb311898-1200x630.svg
layout: provider
modified: '2026-12-18'
name: Penfold
nav: Providers
network: true
overview: 'Penfold is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pensions, Fintech, Auto-Enrolment, and Employee Benefits.


  Penfold''s developer surface includes support, getting-started guide, documentation, and 11 more developer resources.'
plans:
- name: Penfold Plans Pricing
  plan_count: 26
  slug: penfold-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 21.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 17.9
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Penfold Domain Security
  slug: penfold-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: penfold
tags:
- Company
- Pensions
- Fintech
- Auto-Enrolment
- Employee Benefits
website: https://getpenfold.com
---
