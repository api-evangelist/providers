---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Mapnostics API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Mapnostics API
  slug: mapnostics-com-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mapnostics-com/plans/mapnostics-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mapnostics-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mapnostics-com/rules/mapnostics-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mapnostics-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mapnostics-com/vocabulary/mapnostics-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mapnostics-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mapnostics-com/conformance/mapnostics-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mapnostics-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mapnostics-com/llms/mapnostics-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mapnostics-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mapnostics-com/hosts/mapnostics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mapnostics-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mapnostics-com/vendors/mapnostics-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mapnostics-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mapnostics.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mapnostics.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mapnostics.com/docs/quick-start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mapnostics
- group: auth
  href: https://artifacts.apis.io/mapnostics-com/security/mapnostics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mapnostics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mapnostics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mapnostics.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mapnostics.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.mapnostics.com/blog
- group: docs
  title: ''
  type: Guides
  url: https://www.mapnostics.com/guides
- group: auth
  title: ''
  type: Security
  url: https://www.mapnostics.com/security
coverage:
  checked: '2026-11-18'
  detail: Documentation pages are rendered via a JavaScript SPA, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.mapnostics.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Mapnostics provides a codebase intelligence platform that uses AI to analyze repositories, detect dead code, predict impact of changes, and surface risk metrics. It offers features like impact simulation, health scores, secret detection, and onboarding guidance, helping engineering teams prevent bugs and reduce technical debt before shipping.
image: https://www.mapnostics.com/opengraph-image?5780deb4b5bc904a
layout: provider
modified: '2026-11-17'
name: Mapnostics
nav: Providers
network: true
overview: 'Mapnostics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Code Intelligence, DevOps, and Static Analysis.


  The Mapnostics catalog on APIs.io includes 1 Spectral governance ruleset.


  Mapnostics'' developer surface includes getting-started guide, documentation, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Mapnostics Plans Pricing
  plan_count: 3
  slug: mapnostics-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Mapnostics API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: mapnostics-com-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 28.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.98
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
  provenance:
    conformance: derived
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mapnostics-com/mapnostics-com-2026-12-08T230043.png
security:
- kind: domain-security
  name: Mapnostics Domain Security
  slug: mapnostics-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mapnostics-com
tags:
- Company
- Artificial Intelligence
- Code Intelligence
- DevOps
- Static Analysis
website: https://mapnostics.com/
---
