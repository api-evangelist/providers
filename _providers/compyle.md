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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Compyle provides case management and data collection software; API documentation is hosted on Clear Impact platform.
  name: Compyle API
  slug: compyle-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/compyle/plans/compyle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/compyle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/compyle/changelog/compyle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/compyle-changelog.yml
- group: other
  href: https://artifacts.apis.io/compyle/a2a/compyle-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/compyle-a2a.yml
- group: agent
  href: https://artifacts.apis.io/compyle/well-known/compyle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/compyle-well-known.yml
- group: other
  href: https://artifacts.apis.io/compyle/hosts/compyle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compyle-hosts.yml
- group: other
  href: https://artifacts.apis.io/compyle/vendors/compyle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/compyle-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.compyleenvironmental.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.compyleenvironmental.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.compyleenvironmental.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.compyle.ai/quickstart/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.compyle.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.compyle.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/compyle/security/compyle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compyle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.compyleenvironmental.com
coverage:
  checked: '2026-12-14'
  detail: Documentation is provided as HTML pages on Clear Impact without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://clearimpact.com/compyle/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Compyle Environmental provides Phase I Environmental Site Assessments, SBA Risk and Site Review Assessments (RSRAs) and Transaction Screen reports. The reports are signed by an Environmental Professional meeting 40 CFR 312.10 and are offered to lenders, buyers, brokers and attorneys for property transactions. Services are delivered nationwide with fixed pricing and delivery dates.
image: https://www.compyleenvironmental.com/og-default.png
layout: provider
modified: '2026-12-14'
name: Compyle Environmental
nav: Providers
network: true
overview: 'Compyle Environmental is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Environmental Due Diligence, Phase I ESA, SBA RSRA, and Real Estate.


  Compyle Environmental''s developer surface includes changelog, pricing, getting-started guide, documentation, API reference, and 9 more developer resources.'
plans:
- name: Compyle Environmental Plans Pricing
  plan_count: 13
  slug: compyle-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 22.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.16
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 22.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Compyle Environmental Domain Security
  slug: compyle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: compyle
tags:
- Environmental Due Diligence
- Phase I ESA
- SBA RSRA
- Real Estate
website: https://www.compyleenvironmental.com
---
