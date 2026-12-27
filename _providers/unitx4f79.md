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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: UnitX provides AI‑powered visual inspection APIs as described in their documentation.
  name: UnitX API
  slug: unitx-api
- description: UnitX API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: UnitX API
  slug: unitx4f79-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/unitx4f79/vendors/unitx4f79-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unitx4f79-vendors.yml
- group: design
  href: https://artifacts.apis.io/unitx4f79/rules/unitx4f79-rules.yml
  title: ''
  type: Spectral
  url: rules/unitx4f79-rules.yml
- group: design
  href: https://artifacts.apis.io/unitx4f79/vocabulary/unitx4f79-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unitx4f79-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/unitx4f79/changelog/unitx4f79-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unitx4f79-changelog.yml
- group: design
  href: https://artifacts.apis.io/unitx4f79/conformance/unitx4f79-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unitx4f79-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unitx4f79/llms/unitx4f79-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unitx4f79-llms.txt
- group: agent
  href: https://artifacts.apis.io/unitx4f79/well-known/unitx4f79-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unitx4f79-well-known.yml
- group: other
  href: https://artifacts.apis.io/unitx4f79/hosts/unitx4f79-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unitx4f79-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unitxlabs.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unitxlabs.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.unitxlabs.com/category/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.unitxlabs.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.unitxlabs.com/category/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unitxlabs.com/
- group: auth
  href: https://artifacts.apis.io/unitx4f79/security/unitx4f79-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unitx4f79-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unitxlabs.com
coverage:
  checked: '2026-12-25'
  detail: Documentation is publicly readable HTML but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://docs.unitxlabs.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: UnitX provides AI‑powered visual inspection solutions for manufacturers, enabling high‑accuracy in‑line defect detection across automotive, EV battery, and electronics production. Their platform leverages computer‑vision models to identify defects in real time, reducing waste and improving quality control. The company markets its technology to factories seeking rapid deployment of advanced inspection capabilities without extensive hardware changes.
layout: provider
modified: '2026-12-24'
name: UnitX
nav: Providers
network: true
overview: 'UnitX is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Manufacturing, Visual Inspection, Computer Vision, and Quality Control.


  The UnitX catalog on APIs.io includes 1 Spectral governance ruleset.


  UnitX''s developer surface includes changelog, engineering blog, documentation, and 13 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: UnitX API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: unitx4f79-rules
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 19.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.02
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UnitX Domain Security
  slug: unitx4f79-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unitx4f79
tags:
- Artificial Intelligence
- Manufacturing
- Visual Inspection
- Computer Vision
- Quality Control
website: https://www.unitxlabs.com
---
