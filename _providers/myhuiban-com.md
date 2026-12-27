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
  band: agent-ready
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: MyHuiban Agentic Access
  operation_count: 9
  slug: myhuiban-com-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.myhuiban.com
  baseurl_source: declared
  description: The Auth API from MyHuiban — 1 operation(s) for auth.
  name: MyHuiban Auth API
  slug: myhuiban-com-auth-api
- baseURL: https://www.myhuiban.com
  baseurl_source: declared
  description: The Conferences API from MyHuiban — 3 operation(s) for conferences.
  name: MyHuiban Conferences API
  slug: myhuiban-com-conferences-api
- baseURL: https://www.myhuiban.com
  baseurl_source: declared
  description: The Journals API from MyHuiban — 3 operation(s) for journals.
  name: MyHuiban Journals API
  slug: myhuiban-com-journals-api
- baseURL: https://www.myhuiban.com
  baseurl_source: declared
  description: The Researchers API from MyHuiban — 1 operation(s) for researchers.
  name: MyHuiban Researchers API
  slug: myhuiban-com-researchers-api
- baseURL: https://www.myhuiban.com
  baseurl_source: declared
  description: The Statistics API from MyHuiban — 1 operation(s) for statistics.
  name: MyHuiban Statistics API
  slug: myhuiban-com-statistics-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/myhuiban-com/capabilities/myhuiban-com-capability-edges.yml
  title: MyHuiban Business Capability Map
  type: CapabilityMap
  url: capabilities/myhuiban-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/myhuiban-com/agentic-access/myhuiban-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myhuiban-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/myhuiban-com/rules/myhuiban-com-rules.yml
  title: ''
  type: Spectral
  url: rules/myhuiban-com-rules.yml
- group: design
  href: https://artifacts.apis.io/myhuiban-com/json-ld/myhuiban-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/myhuiban-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/myhuiban-com/vocabulary/myhuiban-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/myhuiban-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/myhuiban-com/data-model/myhuiban-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/myhuiban-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/myhuiban-com/errors/myhuiban-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/myhuiban-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/myhuiban-com/conformance/myhuiban-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myhuiban-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/myhuiban-com/llms/myhuiban-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myhuiban-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/myhuiban-com/well-known/myhuiban-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/myhuiban-com-security.txt
- group: auth
  href: https://artifacts.apis.io/myhuiban-com/well-known/myhuiban-com-myhuiban-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/myhuiban-com-myhuiban-security.txt
- group: agent
  href: https://artifacts.apis.io/myhuiban-com/well-known/myhuiban-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myhuiban-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/myhuiban-com/hosts/myhuiban-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myhuiban-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/myhuiban-com/vendors/myhuiban-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myhuiban-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.myhuiban.com/journals/field/security
- group: start
  title: ''
  type: Login
  url: https://www.myhuiban.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.myhuiban.com/journals/field/management
- group: auth
  href: https://artifacts.apis.io/myhuiban-com/authentication/myhuiban-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myhuiban-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/myhuiban-com/security/myhuiban-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/myhuiban-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/myhuiban-com/security/myhuiban-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myhuiban-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.myhuiban.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.myhuiban.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.myhuiban.com/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myhuiban.com/privacy
created: '2026-11-18'
description: MyHuiban operates a conference and journal indexing platform that aggregates CFP deadlines, rankings, and researcher data across computer science venues. It provides tools for browsing conferences, journals, and fields, offers email alerts, deadline reminders, and a comparison feature for side‑by‑side venue analysis. The service supports multiple languages and supplies an API for developers to access conference data programmatically.
image: https://www.myhuiban.com/images/logo.png
json_schemas:
- name: ApiResponse
  property_count: 4
  slug: myhuiban-com-api-response
- name: LoginRequest
  property_count: 2
  slug: myhuiban-com-login-request
- name: Researcher
  property_count: 14
  slug: myhuiban-com-researcher
jsonld:
- class_count: 6
  name: Myhuiban Com Context
  property_count: 42
  slug: myhuiban-com-context
layout: provider
modified: '2026-11-18'
name: MyHuiban
nav: Providers
network: true
overview: 'MyHuiban publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth API, Conferences API, Journals API, and 2 more. Tagged areas include Conferences, Indexing, Academic, and Data.


  The MyHuiban catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MyHuiban''s developer surface includes authentication, documentation, API reference, and 21 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: MyHuiban API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: myhuiban-com-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 18.4
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.87
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 35.6
    contract_quality: 70.0
    developer_ergonomics: 27.9
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MyHuiban Authentication
  slug: myhuiban-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: MyHuiban Domain Security
  slug: myhuiban-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MyHuiban Vulnerability Disclosure
  slug: myhuiban-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: myhuiban-com
tags:
- Conferences
- Indexing
- Academic
- Data
website: https://www.myhuiban.com/
---
