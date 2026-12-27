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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Masaischool platform providing course and admin operations.
  name: Masaischool API
  slug: masaischool-api
- description: 'FastAPI API: 257 operations.'
  name: FastAPI API
  slug: fastapi-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/masaischool/rules/masaischool-rules.yml
  title: ''
  type: Spectral
  url: rules/masaischool-rules.yml
- group: design
  href: https://artifacts.apis.io/masaischool/json-ld/masaischool-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/masaischool-context.jsonld
- group: design
  href: https://artifacts.apis.io/masaischool/vocabulary/masaischool-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/masaischool-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/masaischool/data-model/masaischool-data-model.yml
  title: ''
  type: DataModel
  url: data-model/masaischool-data-model.yml
- group: design
  href: https://artifacts.apis.io/masaischool/errors/masaischool-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/masaischool-problem-types.yml
- group: design
  href: https://artifacts.apis.io/masaischool/conformance/masaischool-conformance.yml
  title: ''
  type: Conformance
  url: conformance/masaischool-conformance.yml
- group: other
  href: https://artifacts.apis.io/masaischool/hosts/masaischool-hosts.yml
  title: ''
  type: Hosts
  url: hosts/masaischool-hosts.yml
- group: other
  href: https://artifacts.apis.io/masaischool/vendors/masaischool-vendors.yml
  title: ''
  type: Vendors
  url: vendors/masaischool-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.masaischool.com/signup?dataKey=fde&returnTo=https%3A%2F%2Fadmissions.masaischool.com%2Fiit-roorkee%2Fcourse%2Ffde
- group: auth
  href: https://artifacts.apis.io/masaischool/security/masaischool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/masaischool-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.masaischool.com
created: '2026-12-16'
description: Masaischool offers a Forward Deployed Engineer (FDE) training program in partnership with iHUB DivyaSampark at IIT Roorkee. The seven‑month, instructor‑led online course teaches participants to build and deploy AI agents for real‑world enterprise customers, covering data engineering, LLM foundations, controlled agents, and production engineering. Students gain hands‑on experience with Python, SQL, FastAPI, OpenAI APIs, and cloud deployment tools, culminating in a capstone project delivering a complete AI solution for a simulated client.
image: https://cdn.masaischool.com/general/og-image.webp-1793609231149-1793609231191.webp
json_schemas:
- name: GetApplication
  property_count: 35
  slug: masaischool-get-application
- name: GetIITEntranceTestStatus
  property_count: 20
  slug: masaischool-get-iitentrance-test-status
- name: GetProfile
  property_count: 44
  slug: masaischool-get-profile
- name: GetUnappliedBatch
  property_count: 20
  slug: masaischool-get-unapplied-batch
- name: PatchProfile
  property_count: 26
  slug: masaischool-patch-profile
- name: ProfileByAdmin
  property_count: 23
  slug: masaischool-profile-by-admin
jsonld:
- class_count: 120
  name: Masaischool Context
  property_count: 204
  slug: masaischool-context
layout: provider
modified: '2026-12-16'
name: Masaischool
nav: Providers
network: true
overview: 'Masaischool publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including FastAPI API, and 1 more. Tagged areas include Artificial Intelligence, Certification, and Enterprise AI.


  The Masaischool catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Masaischool''s developer surface includes signup flow and 10 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Masaischool API Rules
  rule_count: 41
  severity_counts:
    error: 26
    hint: 0
    info: 4
    warn: 11
  slug: masaischool-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 15.1
      score: 8.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.91
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Masaischool Domain Security
  slug: masaischool-domain-security
  summary_line: TLSv1.3 · DMARC
slug: masaischool
tags:
- Artificial Intelligence
- Certification
- Enterprise AI
website: https://www.masaischool.com
---
