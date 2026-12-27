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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GraphQL API providing access to Seemplicity's exposure management data and actions.
  name: Seemplicity GraphQL API
  slug: seemplicity-graphql-api
- baseURL: https://api.seemplicity.io
  baseurl_source: declared
  description: Seemplicity API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Seemplicity API
  slug: seemplicity-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/seemplicity/llms/seemplicity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seemplicity-llms.txt
- group: design
  href: https://artifacts.apis.io/seemplicity/rules/seemplicity-rules.yml
  title: ''
  type: Spectral
  url: rules/seemplicity-rules.yml
- group: design
  href: https://artifacts.apis.io/seemplicity/json-ld/seemplicity-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seemplicity-context.jsonld
- group: design
  href: https://artifacts.apis.io/seemplicity/vocabulary/seemplicity-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seemplicity-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/seemplicity/data-model/seemplicity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seemplicity-data-model.yml
- group: auth
  href: https://artifacts.apis.io/seemplicity/authentication/seemplicity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seemplicity-authentication.yml
- group: design
  href: https://artifacts.apis.io/seemplicity/conformance/seemplicity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seemplicity-conformance.yml
- group: other
  href: https://artifacts.apis.io/seemplicity/hosts/seemplicity-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/seemplicity-hosts.yml
- group: other
  href: https://artifacts.apis.io/seemplicity/vendors/seemplicity-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/seemplicity-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seemplicity.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seemplicity.ai/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://seemplicity.ai/news/
- group: other
  title: ''
  type: Leadership
  url: https://seemplicity.ai/leadership/
- group: company
  title: ''
  type: Blog
  url: https://seemplicity.ai/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.seemplicity.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.seemplicity.io/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.seemplicity.io/
- group: auth
  href: https://artifacts.apis.io/seemplicity/security/seemplicity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seemplicity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seemplicity.ai
coverage:
  checked: '2026-12-24'
  detail: Documentation provides a GraphQL API but no machine‑readable schema was found.
  evidence:
  - status: 200
    url: https://developers.seemplicity.io/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Seemplicity provides AI‑driven exposure response and remediation solutions, turning vulnerability data into actionable remediation. Their platform automates detection, validation, and fixing of security exposures, helping organizations reduce risk and accelerate response times. The service integrates with existing security tools and offers a SaaS solution for modern security operations.
image: https://seemplicity.ai/wp-content/uploads/2026/05/seemplisity.png
json_schemas:
- name: PostApiV1Request
  property_count: 2
  slug: seemplicity-post-api-v1-request
- name: PostApiV1Response
  property_count: 4
  slug: seemplicity-post-api-v1-response
- name: PostResponse
  property_count: 1
  slug: seemplicity-post-response
jsonld:
- class_count: 3
  name: Seemplicity Context
  property_count: 6
  slug: seemplicity-context
layout: provider
modified: '2026-12-21'
name: Seemplicity
nav: Providers
network: true
overview: 'Seemplicity is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Artificial Intelligence, Exposure Management, Software-as-a-Service, and Automation.


  The Seemplicity catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Seemplicity''s developer surface includes authentication, engineering blog, API reference, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Seemplicity API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: seemplicity-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 27.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 41.9
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Seemplicity Authentication
  slug: seemplicity-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Seemplicity Domain Security
  slug: seemplicity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seemplicity
tags:
- Security
- Artificial Intelligence
- Exposure Management
- Software-as-a-Service
- Automation
- Company
website: https://seemplicity.ai
---
