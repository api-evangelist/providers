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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Stackerscan API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Stackerscan API
  slug: stackerscan-com-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/stackerscan-com/capabilities/stackerscan-com-capability-edges.yml
  title: Stackerscan Business Capability Map
  type: CapabilityMap
  url: capabilities/stackerscan-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/stackerscan-com/plans/stackerscan-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackerscan-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stackerscan-com/rules/stackerscan-com-rules.yml
  title: ''
  type: Spectral
  url: rules/stackerscan-com-rules.yml
- group: design
  href: https://artifacts.apis.io/stackerscan-com/vocabulary/stackerscan-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stackerscan-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/stackerscan-com/changelog/stackerscan-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stackerscan-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/stackerscan-com/conformance/stackerscan-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stackerscan-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stackerscan-com/llms/stackerscan-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stackerscan-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/stackerscan-com/well-known/stackerscan-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stackerscan-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stackerscan-com/hosts/stackerscan-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stackerscan-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stackerscan-com/vendors/stackerscan-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stackerscan-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.stackerscan.com/register
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.stackerscan.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.stackerscan.com/whats-new
- group: auth
  href: https://artifacts.apis.io/stackerscan-com/security/stackerscan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackerscan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stackerscan.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.stackerscan.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stackerscan.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stackerscan.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stackerscan.com/privacy
created: '2026-11-25'
description: Stackerscan provides an AI‑powered precious metals portfolio tracker that lets users add gold, silver, platinum, palladium, copper, nickel and Goldbacks by searching, scanning receipts or importing spreadsheets. The service offers real‑time spot prices, deep analytics, ROI calculations and secure encrypted storage, with a free tier that includes 15 credits and pay‑as‑you‑go pricing for additional scans. It aims to give collectors transparent, up‑to‑date valuations and detailed insights into their holdings.
image: https://www.stackerscan.com/brand/og-1200.png
layout: provider
modified: '2026-11-25'
name: Stackerscan
nav: Providers
network: true
overview: 'Stackerscan is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Precious Metals, Portfolio Tracker, Artificial Intelligence, and Finance.


  The Stackerscan catalog on APIs.io includes 1 Spectral governance ruleset.


  Stackerscan''s developer surface includes changelog, signup flow, documentation, pricing, and 15 more developer resources.'
plans:
- name: Stackerscan Plans Pricing
  plan_count: 3
  slug: stackerscan-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Stackerscan API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: stackerscan-com-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 32.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.25
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 10.7
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.2
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stackerscan Domain Security
  slug: stackerscan-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stackerscan-com
tags:
- Company
- Precious Metals
- Portfolio Tracker
- Artificial Intelligence
- Finance
website: https://www.stackerscan.com/
---
