---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://sandboxbanking.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.ncino.com/solutions/integrations — a different registrable domain (sandboxbanking.com -> ncino.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Sandbox Banking Agentic Access
  operation_count: 15
  slug: sandbox-banking-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- description: The Mock Bank API provides a sandbox environment for testing and developing banking integrations without connecting to production core banking systems. It simulates standard banking operations includi
  name: Mock Bank API
  slug: mockbank
- baseURL: https://{tenant}.sandboxbanking.com/api
  baseurl_source: declared
  description: Core banking and fintech adapter management.
  name: Sandbox Banking Adapters API
  slug: sandbox-banking-adapters-api
- baseURL: https://{tenant}.sandboxbanking.com/api
  baseurl_source: declared
  description: Field mapping configuration.
  name: Sandbox Banking Field Mappings API
  slug: sandbox-banking-field-mappings-api
- baseURL: https://{tenant}.sandboxbanking.com/api
  baseurl_source: declared
  description: Integration workflow management.
  name: Sandbox Banking Integrations API
  slug: sandbox-banking-integrations-api
- baseURL: https://{tenant}.sandboxbanking.com/api
  baseurl_source: declared
  description: Integration run audit log access.
  name: Sandbox Banking Run History API
  slug: sandbox-banking-run-history-api
- baseURL: https://{tenant}.sandboxbanking.com/api
  baseurl_source: declared
  description: Service request adapter operations.
  name: Sandbox Banking Service Requests API
  slug: sandbox-banking-service-requests-api
- baseURL: https://{tenant}.sandboxbanking.com/api
  baseurl_source: declared
  description: Value mapping table management.
  name: Sandbox Banking Value Mappings API
  slug: sandbox-banking-value-mappings-api
artifact_total: 27
collections:
- collection_type: open
  name: Sandbox Banking Glyue Integration Gateway Adapters API
  slug: open-sandbox-banking-adapters-api
- collection_type: open
  name: Sandbox Banking Glyue Integration Gateway Adapters Field Mappings API
  slug: open-sandbox-banking-field-mappings-api
- collection_type: open
  name: Sandbox Banking Glyue Integration Gateway API
  slug: open-sandbox-banking-glyue
- collection_type: open
  name: Sandbox Banking Glyue Integration Gateway Adapters Integrations API
  slug: open-sandbox-banking-integrations-api
- collection_type: open
  name: Sandbox Banking Glyue Integration Gateway Adapters Run History API
  slug: open-sandbox-banking-run-history-api
- collection_type: open
  name: Sandbox Banking Glyue Integration Gateway Adapters Service Requests API
  slug: open-sandbox-banking-service-requests-api
- collection_type: open
  name: Sandbox Banking Glyue Integration Gateway Adapters Value Mappings API
  slug: open-sandbox-banking-value-mappings-api
common:
- group: commercial
  href: https://artifacts.apis.io/sandbox-banking/plans/sandbox-banking-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sandbox-banking-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sandbox-banking/rate-limits/sandbox-banking-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sandbox-banking-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sandbox-banking/finops/sandbox-banking-finops.yml
  title: ''
  type: FinOps
  url: finops/sandbox-banking-finops.yml
- group: agent
  href: https://artifacts.apis.io/sandbox-banking/agentic-access/sandbox-banking-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sandbox-banking-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sandbox-banking/security/sandbox-banking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sandbox-banking-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sandbox-banking/authentication/sandbox-banking-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sandbox-banking-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sandboxbanking
- group: docs
  title: Glyue Integration Gateway Documentation
  type: Documentation
  url: https://glyue.docs.sandboxbanking.com/
- group: docs
  title: nCino Integration Gateway
  type: Documentation
  url: https://www.ncino.com/solutions/integrations
- group: docs
  title: Mock Bank API Documentation
  type: Documentation
  url: https://mockbank.docs.sandboxbanking.com/
- group: company
  title: Sandbox Banking Website
  type: Website
  url: https://sandboxbanking.com/
- group: design
  href: https://artifacts.apis.io/sandbox-banking/rules/sandbox-banking-rules.yml
  title: Sandbox Banking API Spectral Rules
  type: SpectralRules
  url: rules/sandbox-banking-rules.yml
- group: docs
  href: https://artifacts.apis.io/sandbox-banking/json-schema/sandbox-banking-integration-schema.json
  title: Sandbox Banking Integration Schema
  type: JSONSchema
  url: json-schema/sandbox-banking-integration-schema.json
- group: design
  href: https://artifacts.apis.io/sandbox-banking/json-structure/sandbox-banking-integration-structure.json
  title: Sandbox Banking Integration Structure
  type: JSONStructure
  url: json-structure/sandbox-banking-integration-structure.json
- group: design
  href: https://artifacts.apis.io/sandbox-banking/json-ld/sandbox-banking-context.jsonld
  title: Sandbox Banking JSON-LD Context
  type: JSONLDContext
  url: json-ld/sandbox-banking-context.jsonld
- group: build
  href: https://artifacts.apis.io/sandbox-banking/examples/sandbox-banking-list-integrations-example.json
  title: Sandbox Banking List Integrations Example
  type: Examples
  url: examples/sandbox-banking-list-integrations-example.json
- group: build
  href: https://artifacts.apis.io/sandbox-banking/examples/sandbox-banking-run-integration-example.json
  title: Sandbox Banking Run Integration Example
  type: Examples
  url: examples/sandbox-banking-run-integration-example.json
- group: design
  href: https://artifacts.apis.io/sandbox-banking/vocabulary/sandbox-banking-vocabulary.yml
  title: Sandbox Banking Vocabulary
  type: Vocabulary
  url: vocabulary/sandbox-banking-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://glyue.docs.sandboxbanking.com/llms.txt
created: '2024-12-25'
description: Sandbox Banking (now nCino Integration Gateway) is an Integration Platform as a Service (iPaaS) purpose-built for financial institutions. The platform enables banks and credit unions to connect core banking systems (Fiserv, Jack Henry, FIS, and 14+ other cores) with fintech applications, loan origination systems, CRMs, KYC/AML providers, and 50+ financial services solutions. Glyue, the core integration framework, provides low-code workflow automation with Python extensibility, audit trails, role-based access control, and regulatory compliance features aligned with CFPB Section 1033, GLBA, and FFIEC guidelines.
examples:
- key_count: 4
  name: Sandbox Banking List Integrations Example
  slug: sandbox-banking-list-integrations-example
- key_count: 4
  name: Sandbox Banking Run Integration Example
  slug: sandbox-banking-run-integration-example
finops:
- has_sources: false
  method: generated
  name: Sandbox Banking Finops
  primary_unit: request
  service_category: API
  slug: sandbox-banking-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sandbox-banking.png
json_schemas:
- name: Sandbox Banking Integration
  property_count: 13
  slug: sandbox-banking-integration
json_structures:
- name: Sandbox Banking Integration Structure
  property_count: 0
  slug: sandbox-banking-integration-structure
jsonld:
- class_count: 43
  name: Sandbox Banking Context
  property_count: 0
  slug: sandbox-banking-context
layout: provider
modified: '2026-05-19'
name: Sandbox Banking
nav: Providers
network: true
overview: 'Sandbox Banking publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Adapters API, Field Mappings API, Integrations API, and 4 more. Tagged areas include API Integration, Banking, Core Banking, Credit Union, and Financial Services.


  The Sandbox Banking catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sandbox Banking''s developer surface includes authentication, documentation, code examples, and 16 more developer resources.'
plans:
- name: Sandbox Banking Plans Pricing
  plan_count: 3
  slug: sandbox-banking-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Sandbox Banking Rate Limits
  slug: sandbox-banking-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sandbox Banking — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sandbox-banking-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Sandbox Banking API Rules
  rule_count: 13
  severity_counts:
    error: 4
    hint: 0
    info: 2
    warn: 7
  slug: sandbox-banking-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 20.4
      score: 9.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.78
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 68.3
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 30.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sandbox-banking/sandbox-banking-2026-06-20T193408.png
security:
- kind: authentication
  name: Sandbox Banking Authentication
  slug: sandbox-banking-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sandbox Banking Domain Security
  slug: sandbox-banking-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sandbox-banking
tags:
- API Integration
- Banking
- Core Banking
- Credit Union
- Financial Services
- Fintech
- Integration Platform
- iPaaS
- Open Banking
website: https://sandboxbanking.com/
---
