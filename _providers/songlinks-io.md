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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Songlinks Agentic Access
  operation_count: 7
  slug: songlinks-io-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://songlinks.io/v1
  baseurl_source: declared
  description: Find the people who write under a name.
  name: Songlinks Lookup API
  slug: songlinks-io-lookup-api
- baseURL: https://songlinks.io/v1
  baseurl_source: declared
  description: Read stored persons, by person ID or by IPI name number.
  name: Songlinks Persons API
  slug: songlinks-io-persons-api
- baseURL: https://songlinks.io/v1
  baseurl_source: declared
  description: What is serving, and whether it is up.
  name: Songlinks Service API
  slug: songlinks-io-service-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/songlinks-io/agentic-access/songlinks-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/songlinks-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/songlinks-io/rules/songlinks-io-rules.yml
  title: ''
  type: Spectral
  url: rules/songlinks-io-rules.yml
- group: design
  href: https://artifacts.apis.io/songlinks-io/json-ld/songlinks-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/songlinks-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/songlinks-io/vocabulary/songlinks-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/songlinks-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/songlinks-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/songlinks-io/data-model/songlinks-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/songlinks-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/songlinks-io/errors/songlinks-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/songlinks-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/songlinks-io/conformance/songlinks-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/songlinks-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/songlinks-io/llms/songlinks-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/songlinks-io-llms.txt
- group: other
  href: https://artifacts.apis.io/songlinks-io/hosts/songlinks-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/songlinks-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/songlinks-io/vendors/songlinks-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/songlinks-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/songlinks-io/packages/songlinks-io-packages.yml
  title: ''
  type: SDKs
  url: packages/songlinks-io-packages.yml
- group: build
  href: https://artifacts.apis.io/songlinks-io/packages/songlinks-io-packages.yml
  title: ''
  type: Packages
  url: packages/songlinks-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://songlinks.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://songlinks.io/privacy.html
- group: docs
  title: ''
  type: Documentation
  url: https://songlinks.io/guides
- group: docs
  title: ''
  type: APIReference
  url: https://songlinks.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/songlinks-io/security/songlinks-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/songlinks-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://songlinks.io/
created: '2026-11-25'
description: Songlinks provides a free songwriter lookup service that aggregates music rights‑registration data to link multiple registrations, name variations, and IPI numbers to a single songwriter identity. It helps songwriters, managers, and publishing administrators verify and correct songwriter records, offering both a web interface and an MCP server for AI assistants. The platform is in beta and aims to simplify rights management across databases.
image: https://songlinks.io/og-image.png
json_schemas:
- name: LookupResponse
  property_count: 16
  slug: songlinks-io-lookup-response
- name: PersonResponse
  property_count: 21
  slug: songlinks-io-person-response
- name: SongwritersResponse
  property_count: 2
  slug: songlinks-io-songwriters-response
- name: VersionResponse
  property_count: 8
  slug: songlinks-io-version-response
- name: WritersResponse
  property_count: 3
  slug: songlinks-io-writers-response
jsonld:
- class_count: 35
  name: Songlinks Io Context
  property_count: 142
  slug: songlinks-io-context
layout: provider
modified: '2026-11-25'
name: Songlinks
nav: Providers
network: true
overview: 'Songlinks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Lookup API, Persons API, and Service API. Tagged areas include Songwriter, Music Rights, Lookup, Free, and Beta.


  The Songlinks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Songlinks'' developer surface includes documentation, API reference, and 17 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Songlinks API Rules
  rule_count: 46
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 5
  slug: songlinks-io-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 37.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.67
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Songlinks Domain Security
  slug: songlinks-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: songlinks-io
  slug: songlinks-io-main
  url: https://artifacts.apis.io/songlinks-io/skills/songlinks-io-main.md
slug: songlinks-io
tags:
- Songwriter
- Music Rights
- Lookup
- Free
- Beta
website: https://songlinks.io/
---
