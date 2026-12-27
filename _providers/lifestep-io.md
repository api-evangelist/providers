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
  score: 15.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: LifeStep Agentic Access
  operation_count: 2
  slug: lifestep-io-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.lifestep.io
  baseurl_source: declared
  description: The Inspection API from LifeStep — 1 operation(s) for inspection.
  name: LifeStep Inspection API
  slug: lifestep-io-inspection-api
- baseURL: https://api.lifestep.io
  baseurl_source: declared
  description: The Operations API from LifeStep — 1 operation(s) for operations.
  name: LifeStep Operations API
  slug: lifestep-io-operations-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/lifestep-io/agentic-access/lifestep-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lifestep-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lifestep-io/rules/lifestep-io-rules.yml
  title: ''
  type: Spectral
  url: rules/lifestep-io-rules.yml
- group: design
  href: https://artifacts.apis.io/lifestep-io/json-ld/lifestep-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lifestep-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/lifestep-io/vocabulary/lifestep-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lifestep-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lifestep-io/data-model/lifestep-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lifestep-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/lifestep-io/errors/lifestep-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lifestep-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lifestep-io/conformance/lifestep-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lifestep-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/lifestep-io/hosts/lifestep-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lifestep-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/lifestep-io/vendors/lifestep-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lifestep-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lifestep.io/
- group: start
  title: ''
  type: Login
  url: https://lifestep.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/soul-sol/vscode-agent-ops/releases/latest
- group: docs
  title: ''
  type: APIReference
  url: https://api.lifestep.io/docs
- group: auth
  href: https://artifacts.apis.io/lifestep-io/security/lifestep-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifestep-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lifestep.io/
created: '2026-11-15'
description: LifeStep is an online learning platform offering step‑by‑step video courses in Korean, focusing on practical skills such as creating Google accounts, using generative AI for music production, and other digital tasks. The site provides a structured curriculum with multiple stages, targeting beginners and seniors who need guided, hands‑on instruction. It emphasizes clear visual guidance over technical jargon, aiming to make complex processes accessible to a broad audience.
json_schemas:
- name: WorkbookReport
  property_count: 12
  slug: lifestep-io-workbook-report
jsonld:
- class_count: 4
  name: Lifestep Io Context
  property_count: 28
  slug: lifestep-io-context
layout: provider
modified: '2026-11-15'
name: LifeStep
nav: Providers
network: true
overview: 'LifeStep publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Inspection API and Operations API. Tagged areas include Education, Korean, E-Learning, Video Courses, and Beginner Friendly.


  The LifeStep catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LifeStep''s developer surface includes changelog, API reference, and 13 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: LifeStep API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: lifestep-io-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 18.4
      score: 4.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.5
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 56.6
    developer_ergonomics: 7.0
    discoverability: 62.5
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lifestep-io/lifestep-io-2026-12-08T224637.png
security:
- kind: domain-security
  name: LifeStep Domain Security
  slug: lifestep-io-domain-security
  summary_line: TLSv1.3
slug: lifestep-io
tags:
- Education
- Korean
- E-Learning
- Video Courses
- Beginner Friendly
website: https://lifestep.io/
---
