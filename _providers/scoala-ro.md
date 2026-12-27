---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SuperȘcoala Agentic Access
  operation_count: 13
  slug: scoala-ro-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://scoala.ro/api
  baseurl_source: declared
  description: The Client API from SuperȘcoala — 4 operation(s) for client.
  name: SuperȘcoala Client API
  slug: scoala-ro-client-api
- baseURL: https://scoala.ro/api
  baseurl_source: declared
  description: The Public API from SuperȘcoala — 9 operation(s) for public.
  name: SuperȘcoala Public API
  slug: scoala-ro-public-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/scoala-ro/capabilities/scoala-ro-capability-edges.yml
  title: SuperȘcoala Business Capability Map
  type: CapabilityMap
  url: capabilities/scoala-ro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scoala-ro/agentic-access/scoala-ro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scoala-ro-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scoala-ro/rules/scoala-ro-rules.yml
  title: ''
  type: Spectral
  url: rules/scoala-ro-rules.yml
- group: design
  href: https://artifacts.apis.io/scoala-ro/json-ld/scoala-ro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scoala-ro-context.jsonld
- group: design
  href: https://artifacts.apis.io/scoala-ro/vocabulary/scoala-ro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scoala-ro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scoala-ro/data-model/scoala-ro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scoala-ro-data-model.yml
- group: auth
  href: https://artifacts.apis.io/scoala-ro/security/scoala-ro-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/scoala-ro-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/scoala-ro/errors/scoala-ro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scoala-ro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scoala-ro/conformance/scoala-ro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scoala-ro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scoala-ro/llms/scoala-ro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scoala-ro-llms.txt
- group: auth
  href: https://artifacts.apis.io/scoala-ro/well-known/scoala-ro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scoala-ro-security.txt
- group: agent
  href: https://artifacts.apis.io/scoala-ro/well-known/scoala-ro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scoala-ro-well-known.yml
- group: other
  href: https://artifacts.apis.io/scoala-ro/hosts/scoala-ro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scoala-ro-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scoala.ro/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scoala.ro/privacy
- group: start
  title: ''
  type: Login
  url: https://scoala.ro/account/login
- group: docs
  title: ''
  type: APIReference
  url: https://scoala.ro/docs
- group: auth
  href: https://artifacts.apis.io/scoala-ro/authentication/scoala-ro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scoala-ro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scoala-ro/security/scoala-ro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scoala-ro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scoala-ro/security/scoala-ro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scoala-ro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scoala.ro/
created: '2026-11-23'
description: SuperȘcoala is a Romanian educational platform offering video lessons, worksheets, tests, and interactive games across a wide range of school subjects. Recognized by Forbes as the best Romanian educational platform, it serves children, teachers, and parents, aiming to improve learning outcomes through engaging digital content.
image: https://storage.googleapis.com/222uploads/Imagini/SuperScoala-Index.jpg
json_schemas:
- name: Course
  property_count: 15
  slug: scoala-ro-course
- name: Lesson
  property_count: 31
  slug: scoala-ro-lesson
- name: Package
  property_count: 17
  slug: scoala-ro-package
- name: Subject
  property_count: 15
  slug: scoala-ro-subject
- name: SubjectSummary
  property_count: 6
  slug: scoala-ro-subject-summary
jsonld:
- class_count: 6
  name: Scoala Ro Context
  property_count: 56
  slug: scoala-ro-context
layout: provider
modified: '2026-11-23'
name: SuperȘcoala
nav: Providers
network: true
overview: 'SuperȘcoala publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Client API and Public API. Tagged areas include Education, Platform, Romania, Video Lessons, and Interactive.


  The SuperȘcoala catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SuperȘcoala''s developer surface includes API reference, authentication, and 19 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: SuperȘcoala API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: scoala-ro-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 18.4
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.98
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 18.6
    discoverability: 83.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - romania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SuperȘcoala Authentication
  slug: scoala-ro-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SuperȘcoala Domain Security
  slug: scoala-ro-domain-security
  summary_line: TLSv1.2 · HSTS
- kind: vulnerability-disclosure
  name: SuperȘcoala Vulnerability Disclosure
  slug: scoala-ro-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: scoala-ro
tags:
- Education
- Platform
- Romania
- Video Lessons
- Interactive
website: https://scoala.ro/
---
