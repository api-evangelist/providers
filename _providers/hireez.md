---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Documentation for hireEZ EZ Agent API and integration guides.
  name: EZ Agent Documentation
  slug: ez-agent-documentation
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/hireez/plans/hireez-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hireez-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hireez/conformance/hireez-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hireez-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hireez/well-known/hireez-academy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hireez-academy-security.txt
- group: agent
  href: https://artifacts.apis.io/hireez/well-known/hireez-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hireez-well-known.yml
- group: other
  href: https://artifacts.apis.io/hireez/hosts/hireez-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hireez-hosts.yml
- group: other
  href: https://artifacts.apis.io/hireez/vendors/hireez-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hireez-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.hireez.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hireez.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://hireez.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://hireez.com/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://hireez.com/resources/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.hireez.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/hireez/security/hireez-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hireez-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hireez.com/ez-agent/
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.hireez.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: hireEZ provides an AI‑powered recruiting platform that automates sourcing, screening, scheduling, and analytics for enterprise hiring. Their EZ Agent offers conversational AI assistance, while the platform includes talent acquisition tools, recruitment automation, and hiring intelligence across industries such as technology, healthcare, finance, and manufacturing. hireEZ emphasizes data security, compliance, and AI transparency, offering resources like blogs, eBooks, and a support center to help recruiters improve hiring outcomes.
image: https://hireez.com/wp-content/uploads/2026/08/hireez-agent-native.jpg
layout: provider
modified: '2026-12-03'
name: hireEZ
nav: Providers
network: true
overview: 'hireEZ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, Artificial Intelligence, Automation, Enterprise, and Hiring.


  hireEZ''s developer surface includes support, pricing, engineering blog, documentation, and 11 more developer resources.'
plans:
- name: hireEZ Plans Pricing
  plan_count: 2
  slug: hireez-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 15.1
      score: 18.8
      weight: 0.15
    base: 21.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.5
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hireez/hireez-2026-12-08T214735.png
security:
- kind: domain-security
  name: hireEZ Domain Security
  slug: hireez-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: hireez
tags:
- Recruiting
- Artificial Intelligence
- Automation
- Enterprise
- Hiring
website: https://hireez.com/ez-agent/
---
