---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  href: https://artifacts.apis.io/healia/plans/healia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/healia-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/healia/llms/healia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healia-llms.txt
- group: auth
  href: https://artifacts.apis.io/healia/well-known/healia-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/healia-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/healia/well-known/healia-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/healia-app-security.txt
- group: agent
  href: https://artifacts.apis.io/healia/well-known/healia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/healia-well-known.yml
- group: other
  href: https://artifacts.apis.io/healia/hosts/healia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healia-hosts.yml
- group: other
  href: https://artifacts.apis.io/healia/vendors/healia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healia-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.healiahealth.com/
- group: auth
  href: https://artifacts.apis.io/healia/security/healia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.healiahealth.com/
- group: company
  title: ''
  type: Blog
  url: https://healiahealth.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://healiahealth.com/get-started
- group: start
  title: ''
  type: Login
  url: https://app.healiahealth.com/
- group: company
  title: ''
  type: Newsroom
  url: https://healiahealth.com/press
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.healiahealth.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/healia-health
created: '2026-12-16'
description: Healia Health is a Y Combinator-backed health benefits company whose Total Care Option is a spousal health reimbursement arrangement (HRA) that covers out-of-pocket costs on a spouse's health plan for dual-income families, lowering healthcare costs for employers and employees. Its web app presents Healia as an AI-powered health assistant and toolkit for more affordable healthcare, serving employers, employees and brokers.
image: https://cdn.prod.website-files.com/68df3a2943aebd6ecccc936c/68e645ce823782946402317c_healia-og-image.jpg
layout: provider
modified: '2026-12-16'
name: Healia Health
nav: Providers
network: true
overview: 'Healia Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Benefits, HRA, and Employee Benefits.


  Healia Health''s developer surface includes documentation, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: Healia Health Plans Pricing
  plan_count: 1
  slug: healia-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 12.1
      score: 10.9
      weight: 0.15
    base: 19.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.4
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Healia Health Domain Security
  slug: healia-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: healia
tags:
- Company
- Healthcare
- Health Benefits
- HRA
- Employee Benefits
- Insurance
- Artificial Intelligence
website: https://www.healiahealth.com/
---
