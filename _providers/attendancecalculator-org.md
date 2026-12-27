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
- description: Attendance Calculator API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: Attendance Calculator API
  slug: attendancecalculator-org-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/attendancecalculator-org/rules/attendancecalculator-org-rules.yml
  title: ''
  type: Spectral
  url: rules/attendancecalculator-org-rules.yml
- group: design
  href: https://artifacts.apis.io/attendancecalculator-org/json-ld/attendancecalculator-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/attendancecalculator-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/attendancecalculator-org/vocabulary/attendancecalculator-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/attendancecalculator-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/attendancecalculator-org/data-model/attendancecalculator-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/attendancecalculator-org-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://attendancecalculator.org/privacy-policy
- group: design
  href: https://artifacts.apis.io/attendancecalculator-org/conformance/attendancecalculator-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/attendancecalculator-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/attendancecalculator-org/llms/attendancecalculator-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/attendancecalculator-org-llms.txt
- group: auth
  href: https://artifacts.apis.io/attendancecalculator-org/well-known/attendancecalculator-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/attendancecalculator-org-security.txt
- group: agent
  href: https://artifacts.apis.io/attendancecalculator-org/well-known/attendancecalculator-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/attendancecalculator-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/attendancecalculator-org/hosts/attendancecalculator-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/attendancecalculator-org-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://attendancecalculator.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://attendancecalculator.org/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://attendancecalculator.org/blog
- group: auth
  href: https://artifacts.apis.io/attendancecalculator-org/security/attendancecalculator-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/attendancecalculator-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/attendancecalculator-org/security/attendancecalculator-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/attendancecalculator-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://attendancecalculator.org
- group: docs
  title: ''
  type: Documentation
  url: https://attendancecalculator.org/developers
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://attendancecalculator.org
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Attendance Calculator provides a free JSON API delivering official university attendance rules for 26 universities across India, Pakistan, and Malaysia, along with calculations for attendance percentages, allowable missed classes, and required attendance to meet target thresholds. The service offers endpoints for retrieving university-specific policies and performing attendance computations without requiring an API key.
image: https://attendancecalculator.org/opengraph-image
json_schemas:
- name: GetApiV1UniversitiesResponse
  property_count: 16
  slug: attendancecalculator-org-get-api-v1-universities-response
- name: GetApiV1UniversitiesVitAttendanceCalculatorResponse
  property_count: 16
  slug: attendancecalculator-org-get-api-v1-universities-vit-attendance-calculator-response
jsonld:
- class_count: 2
  name: Attendancecalculator Org Context
  property_count: 16
  slug: attendancecalculator-org-context
layout: provider
modified: '2026-12-06'
name: Attendance Calculator
nav: Providers
network: true
overview: 'Attendance Calculator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Attendance, University, and Free.


  The Attendance Calculator catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Attendance Calculator''s developer surface includes engineering blog, documentation, and 15 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Attendance Calculator API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: attendancecalculator-org-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 18.4
      score: 25.4
      weight: 0.15
    base: 22.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.08
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.3
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/attendancecalculator-org/attendancecalculator-org-2026-12-08T193217.png
security:
- kind: domain-security
  name: Attendance Calculator Domain Security
  slug: attendancecalculator-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Attendance Calculator Vulnerability Disclosure
  slug: attendancecalculator-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: attendancecalculator-org
tags:
- Education
- Attendance
- University
- Free
website: https://attendancecalculator.org
---
