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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Professor Otter Agentic Access
  operation_count: 39
  slug: professorotter-com-agentic-access
  summary_line: 39 operations
api_count: 1
apis:
- baseURL: https://professorotter.com
  baseurl_source: declared
  description: The Catalog API from Professor Otter — 39 operation(s) for catalog.
  name: Professor Otter Catalog API
  slug: professorotter-com-catalog-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/professorotter-com/agentic-access/professorotter-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/professorotter-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/professorotter-com/rules/professorotter-com-rules.yml
  title: ''
  type: Spectral
  url: rules/professorotter-com-rules.yml
- group: design
  href: https://artifacts.apis.io/professorotter-com/json-ld/professorotter-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/professorotter-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/professorotter-com/vocabulary/professorotter-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/professorotter-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/professorotter-com/data-model/professorotter-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/professorotter-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/professorotter-com/errors/professorotter-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/professorotter-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/professorotter-com/conformance/professorotter-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/professorotter-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/professorotter-com/llms/professorotter-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/professorotter-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/professorotter-com/well-known/professorotter-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/professorotter-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/professorotter-com/hosts/professorotter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/professorotter-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/professorotter-com/vendors/professorotter-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/professorotter-com-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://professorotter.com/word-searches/playground
- group: docs
  title: ''
  type: APIReference
  url: https://professorotter.com/developers
- group: auth
  href: https://artifacts.apis.io/professorotter-com/security/professorotter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/professorotter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://professorotter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://professorotter.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://professorotter.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://professorotter.com/terms
created: '2026-11-21'
description: Professor Otter provides a free library of printable puzzles and educational activities for kids and families. The site offers word searches, mazes, coloring pages, dot‑to‑dot drawings, crosswords, logic puzzles, and themed PDF books covering topics like animals, holidays, science, and more. All resources are free to print or use online, supporting homeschoolers, classrooms, and parents seeking screen‑free learning tools.
image: https://professorotter.com/opengraph-image
json_schemas:
- name: Bingo
  property_count: 15
  slug: professorotter-com-bingo
- name: CatalogOverview
  property_count: 10
  slug: professorotter-com-catalog-overview
- name: ColorByNumber
  property_count: 0
  slug: professorotter-com-color-by-number
- name: ColoringPage
  property_count: 14
  slug: professorotter-com-coloring-page
- name: Product
  property_count: 12
  slug: professorotter-com-product
- name: SecretCode
  property_count: 16
  slug: professorotter-com-secret-code
jsonld:
- class_count: 20
  name: Professorotter Com Context
  property_count: 68
  slug: professorotter-com-context
layout: provider
modified: '2026-11-21'
name: Professor Otter
nav: Providers
network: true
overview: 'Professor Otter publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Catalog API. Tagged areas include Education, Kids, Printable, Puzzles, and Free.


  The Professor Otter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Professor Otter''s developer surface includes sandbox, API reference, documentation, and 15 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Professor Otter API Rules
  rule_count: 41
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 5
  slug: professorotter-com-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 18.4
      score: 15.4
      weight: 0.15
    base: 38.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.07
  coverage:
    artifact_dirs: 18
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 63.5
    developer_ergonomics: 23.3
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Professor Otter Domain Security
  slug: professorotter-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: professorotter-com
tags:
- Education
- Kids
- Printable
- Puzzles
- Free
website: https://professorotter.com/
---
