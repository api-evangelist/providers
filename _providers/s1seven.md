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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 2.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: S1Seven Agentic Access
  operation_count: 1
  slug: s1seven-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Public API surface of the S1SEVEN marketing website, providing access to website content records.
  name: S1SEVEN Website Content API
  slug: s1seven-website-content-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/s1seven/agentic-access/s1seven-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/s1seven-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/s1seven/rules/s1seven-rules.yml
  title: ''
  type: Spectral
  url: rules/s1seven-rules.yml
- group: design
  href: https://artifacts.apis.io/s1seven/json-ld/s1seven-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/s1seven-context.jsonld
- group: design
  href: https://artifacts.apis.io/s1seven/vocabulary/s1seven-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/s1seven-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/s1seven/data-model/s1seven-data-model.yml
  title: ''
  type: DataModel
  url: data-model/s1seven-data-model.yml
- group: operate
  href: https://artifacts.apis.io/s1seven/changelog/s1seven-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/s1seven-changelog.yml
- group: design
  href: https://artifacts.apis.io/s1seven/errors/s1seven-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/s1seven-problem-types.yml
- group: design
  href: https://artifacts.apis.io/s1seven/conformance/s1seven-conformance.yml
  title: ''
  type: Conformance
  url: conformance/s1seven-conformance.yml
- group: other
  href: https://artifacts.apis.io/s1seven/hosts/s1seven-hosts.yml
  title: ''
  type: Hosts
  url: hosts/s1seven-hosts.yml
- group: other
  href: https://artifacts.apis.io/s1seven/vendors/s1seven-vendors.yml
  title: ''
  type: Vendors
  url: vendors/s1seven-vendors.yml
- group: auth
  href: https://artifacts.apis.io/s1seven/security/s1seven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/s1seven-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.s1seven.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.s1seven.com/
- group: company
  title: ''
  type: Blog
  url: https://s1seven.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://s1seven.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://s1seven.com/terms
- group: company
  title: ''
  type: About
  url: https://s1seven.com/about
created: '2026-11-30'
description: S1Seven provides a digital platform for material conformity automation, enabling buyers and suppliers to define, qualify, certify, and verify material specifications through rule-based logic. The solution digitizes compliance, traceability, and sustainability reporting, offering API‑first integration for enterprises to embed verified material data into procurement, engineering, and regulatory workflows. Backed by industry leaders, S1Seven aims to reduce manual inspections, improve supplier alignment, and support sustainability standards such as ESPR, CPR, and CBAM across global supply chains.
jsonld:
- class_count: 2
  name: S1Seven Context
  property_count: 4
  slug: s1seven-context
layout: provider
modified: '2026-11-30'
name: S1Seven
nav: Providers
network: true
overview: 'S1Seven is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Materials, Compliance, Supply Chain, and Automation.


  The S1Seven catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  S1Seven''s developer surface includes changelog, documentation, engineering blog, and 14 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: S1Seven API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: s1seven-rules
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 20.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.51
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 7.9
    developer_ergonomics: 20.9
    discoverability: 62.5
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: S1Seven Domain Security
  slug: s1seven-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: s1seven
tags:
- Company
- Materials
- Compliance
- Supply Chain
- Automation
website: https://developers.s1seven.com/
---
