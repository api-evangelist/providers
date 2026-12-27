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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    openapi_examples: partial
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Obolus Agentic Access
  operation_count: 7
  slug: obolusfinanz-de-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://www.obolusfinanz.de/api
  baseurl_source: declared
  description: MCP transport and discovery operations
  name: Obolus MCP API
  slug: obolusfinanz-de-mcp-api
- baseURL: https://www.obolusfinanz.de/api
  baseurl_source: declared
  description: Utility resource endpoints
  name: Obolus Resources API
  slug: obolusfinanz-de-resources-api
- baseURL: https://www.obolusfinanz.de/api
  baseurl_source: declared
  description: Direct tool endpoints mirrored from MCP
  name: Obolus Tools API
  slug: obolusfinanz-de-tools-api
- baseURL: https://www.obolusfinanz.de/api
  baseurl_source: declared
  description: OpenAPI discovery endpoint
  name: Obolus Open API
  slug: obolusfinanz-de-open-api-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/obolusfinanz-de/capabilities/obolusfinanz-de-capability-edges.yml
  title: Obolus Business Capability Map
  type: CapabilityMap
  url: capabilities/obolusfinanz-de-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/obolusfinanz-de/agentic-access/obolusfinanz-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/obolusfinanz-de-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/obolusfinanz-de/rules/obolusfinanz-de-rules.yml
  title: ''
  type: Spectral
  url: rules/obolusfinanz-de-rules.yml
- group: design
  href: https://artifacts.apis.io/obolusfinanz-de/json-ld/obolusfinanz-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/obolusfinanz-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/obolusfinanz-de/vocabulary/obolusfinanz-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/obolusfinanz-de-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/obolusfinanz-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/obolusfinanz-de/data-model/obolusfinanz-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/obolusfinanz-de-data-model.yml
- group: design
  href: https://artifacts.apis.io/obolusfinanz-de/errors/obolusfinanz-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/obolusfinanz-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/obolusfinanz-de/conformance/obolusfinanz-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/obolusfinanz-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/obolusfinanz-de/llms/obolusfinanz-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/obolusfinanz-de-llms.txt
- group: other
  href: https://artifacts.apis.io/obolusfinanz-de/hosts/obolusfinanz-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/obolusfinanz-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/obolusfinanz-de/vendors/obolusfinanz-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/obolusfinanz-de-vendors.yml
- group: auth
  href: https://artifacts.apis.io/obolusfinanz-de/authentication/obolusfinanz-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/obolusfinanz-de-authentication.yml
- group: auth
  href: https://artifacts.apis.io/obolusfinanz-de/security/obolusfinanz-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obolusfinanz-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://obolusfinanz.de/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.obolusfinanz.de/de/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.obolusfinanz.de/de
- group: company
  title: ''
  type: Blog
  url: https://www.obolusfinanz.de/de/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.obolusfinanz.de/de/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.obolusfinanz.de/de/datenschutz
- group: operate
  title: ''
  type: Support
  url: https://www.obolusfinanz.de/de/faq
created: '2026-11-19'
description: Obolus provides relocation finance tools for international job offers and moves. Their platform helps users compare net salary, taxes, social contributions, rent and living costs across countries, offering calculators and budgeting tools to assess the financial viability of job offers or relocations. The service aims to give transparent, data‑driven insights for individuals planning to work abroad, supporting decision‑making with detailed cost‑of‑living comparisons and personalized financial scenarios.
image: https://www.obolusfinanz.de/og-image.png
json_schemas:
- name: BerechneRequest
  property_count: 19
  slug: obolusfinanz-de-berechne-request
- name: BerechneResponse
  property_count: 15
  slug: obolusfinanz-de-berechne-response
- name: GenericObject
  property_count: 0
  slug: obolusfinanz-de-generic-object
- name: McpDescriptor
  property_count: 0
  slug: obolusfinanz-de-mcp-descriptor
- name: TaxcompareRequest
  property_count: 12
  slug: obolusfinanz-de-taxcompare-request
- name: TaxcompareResponse
  property_count: 18
  slug: obolusfinanz-de-taxcompare-response
jsonld:
- class_count: 9
  name: Obolusfinanz De Context
  property_count: 57
  slug: obolusfinanz-de-context
layout: provider
modified: '2026-11-19'
name: Obolus
nav: Providers
network: true
overview: 'Obolus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including MCP API, Resources API, Tools API, and 1 more. Tagged areas include Company, Finance, Relocation, Tools, and Salary.


  The Obolus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Obolus'' developer surface includes authentication, documentation, engineering blog, support, and 17 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Obolus API Rules
  rule_count: 48
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 4
  slug: obolusfinanz-de-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.49
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 62.0
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Obolus Authentication
  slug: obolusfinanz-de-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Obolus Domain Security
  slug: obolusfinanz-de-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: obolusfinanz-de-mcp-communicate
  slug: obolusfinanz-de-mcp-communicate
  url: https://artifacts.apis.io/obolusfinanz-de/skills/obolusfinanz-de-mcp-communicate.md
- name: obolusfinanz-de-payroll-and-tax-compare
  slug: obolusfinanz-de-payroll-and-tax-compare
  url: https://artifacts.apis.io/obolusfinanz-de/skills/obolusfinanz-de-payroll-and-tax-compare.md
slug: obolusfinanz-de
tags:
- Company
- Finance
- Relocation
- Tools
- Salary
website: https://obolusfinanz.de/
---
