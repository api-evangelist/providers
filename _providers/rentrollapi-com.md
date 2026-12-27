---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    openapi_examples: verified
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: RentRollAPI Agentic Access
  operation_count: 6
  slug: rentrollapi-com-agentic-access
  summary_line: 6 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://rentrollapi.com
  baseurl_source: declared
  description: Key, usage, and billing management
  name: RentRollAPI Account API
  slug: rentrollapi-com-account-api
- baseURL: https://rentrollapi.com
  baseurl_source: declared
  description: Rent roll extraction and conversion
  name: RentRollAPI Extraction API
  slug: rentrollapi-com-extraction-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/rentrollapi-com/capabilities/rentrollapi-com-capability-edges.yml
  title: RentRollAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/rentrollapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rentrollapi-com/agentic-access/rentrollapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rentrollapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rentrollapi-com/plans/rentrollapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rentrollapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rentrollapi-com/rules/rentrollapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rentrollapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rentrollapi-com/json-ld/rentrollapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rentrollapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rentrollapi-com/vocabulary/rentrollapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rentrollapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rentrollapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rentrollapi-com/data-model/rentrollapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rentrollapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/rentrollapi-com/errors/rentrollapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rentrollapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rentrollapi-com/conformance/rentrollapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rentrollapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rentrollapi-com/llms/rentrollapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rentrollapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rentrollapi-com/hosts/rentrollapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rentrollapi-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/rentrollapi-com/authentication/rentrollapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rentrollapi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rentrollapi-com/security/rentrollapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentrollapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rentrollapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rentrollapi.com/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://rentrollapi.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rentrollapi.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rentrollapi.com/privacy.html
created: '2026-11-23'
description: RentRollAPI provides an automated rent roll extraction service that converts PDF, Excel, or scanned rent roll documents from various property management systems into clean, structured JSON and Excel outputs. It offers AI‑enhanced verification, field‑level accuracy, and supports T12 operating statements. Users can access the API directly, with pricing per document or subscription plans, and a hosted MCP server enables integration with AI agents like Claude or Copilot.
image: https://rentrollapi.com/og-image.png
json_schemas:
- name: ExtractionResult
  property_count: 5
  slug: rentrollapi-com-extraction-result
- name: OperatingStatementResult
  property_count: 5
  slug: rentrollapi-com-operating-statement-result
jsonld:
- class_count: 10
  name: Rentrollapi Com Context
  property_count: 39
  slug: rentrollapi-com-context
layout: provider
modified: '2026-11-23'
name: RentRollAPI
nav: Providers
network: true
overview: 'RentRollAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Account API and Extraction API. Tagged areas include Fintech, Real Estate, Data Extraction, and Automation.


  The RentRollAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RentRollAPI''s developer surface includes authentication, documentation, API reference, and 16 more developer resources.'
plans:
- name: RentRollAPI Plans Pricing
  plan_count: 5
  slug: rentrollapi-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: RentRollAPI API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: rentrollapi-com-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.98
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 29.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RentRollAPI Authentication
  slug: rentrollapi-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RentRollAPI Domain Security
  slug: rentrollapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 2
skills:
- name: rentrollapi-com-extract-multiple-documents
  slug: rentrollapi-com-extract-multiple-documents
  url: https://artifacts.apis.io/rentrollapi-com/skills/rentrollapi-com-extract-multiple-documents.md
- name: rentrollapi-com-manage-account
  slug: rentrollapi-com-manage-account
  url: https://artifacts.apis.io/rentrollapi-com/skills/rentrollapi-com-manage-account.md
slug: rentrollapi-com
tags:
- Fintech
- Real Estate
- Data Extraction
- Automation
website: https://rentrollapi.com/
---
