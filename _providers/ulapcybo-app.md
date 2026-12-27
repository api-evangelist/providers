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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation is provided via HTML pages without a machine‑readable contract.
  name: CYBO Attest API
  slug: cybo-attest-api
- baseURL: https://attest.ulapcybo.app
  baseurl_source: declared
  description: CYBO API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: CYBO API
  slug: ulapcybo-app-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/ulapcybo-app/plans/ulapcybo-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ulapcybo-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ulapcybo-app/rules/ulapcybo-app-rules.yml
  title: ''
  type: Spectral
  url: rules/ulapcybo-app-rules.yml
- group: design
  href: https://artifacts.apis.io/ulapcybo-app/vocabulary/ulapcybo-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ulapcybo-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ulapcybo-app/conformance/ulapcybo-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ulapcybo-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ulapcybo-app/well-known/ulapcybo-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ulapcybo-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/ulapcybo-app/hosts/ulapcybo-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ulapcybo-app-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ulapcybo.app/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ulapcybo.app/
- group: auth
  href: https://artifacts.apis.io/ulapcybo-app/security/ulapcybo-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ulapcybo-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ulapcybo.app/
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are HTML rendered via MkDocs and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://docs.ulapcybo.app/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: CYBO provides an explainable and trustworthy AI platform for cyber security, offering four core applications—Attest, Defend, Attack, and Gen. The engine ensures every decision is explained, traceable, and owned, empowering organizations to understand AI-driven insights and maintain control over cyber defenses. CYBO aims to bridge the gap between advanced AI capabilities and transparent, accountable security operations, fostering trust and reliability in automated cyber threat management.
image: https://ulapcybo.app/og-home.png
layout: provider
modified: '2026-11-27'
name: CYBO
nav: Providers
network: true
overview: 'CYBO is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Cybersecurity, Explainable AI, TrustworthyAI, and Platform.


  The CYBO catalog on APIs.io includes 1 Spectral governance ruleset.


  CYBO''s developer surface includes getting-started guide, documentation, and 8 more developer resources.'
plans:
- name: CYBO Plans Pricing
  plan_count: 1
  slug: ulapcybo-app-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: CYBO API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: ulapcybo-app-rules
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 15.1
      score: 4.3
      weight: 0.15
    base: 18.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.36
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CYBO Domain Security
  slug: ulapcybo-app-domain-security
  summary_line: TLSv1.3
slug: ulapcybo-app
tags:
- Artificial Intelligence
- Cybersecurity
- Explainable AI
- TrustworthyAI
- Platform
website: https://ulapcybo.app/
---
