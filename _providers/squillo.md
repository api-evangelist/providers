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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Squillo Agentic Access
  operation_count: 16
  slug: squillo-agentic-access
  summary_line: 16 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.squillo.io/v1
  baseurl_source: declared
  description: Integration connector configuration
  name: Squillo Connectors API
  slug: squillo-connectors-api
- baseURL: https://api.squillo.io/v1
  baseurl_source: declared
  description: Workflow execution monitoring and management
  name: Squillo Executions API
  slug: squillo-executions-api
- baseURL: https://api.squillo.io/v1
  baseurl_source: declared
  description: Workflow variable and secret management
  name: Squillo Variables API
  slug: squillo-variables-api
- baseURL: https://api.squillo.io/v1
  baseurl_source: declared
  description: Workflow definition and management
  name: Squillo Workflows API
  slug: squillo-workflows-api
artifact_total: 22
collections:
- collection_type: open
  name: Squillo Platform Connectors API
  slug: open-squillo-connectors-api
- collection_type: open
  name: Squillo Platform Connectors Executions API
  slug: open-squillo-executions-api
- collection_type: open
  name: Squillo Platform API
  slug: open-squillo-platform
- collection_type: open
  name: Squillo Platform Connectors Variables API
  slug: open-squillo-variables-api
- collection_type: open
  name: Squillo Platform Connectors Workflows API
  slug: open-squillo-workflows-api
common:
- group: commercial
  href: https://artifacts.apis.io/squillo/plans/squillo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/squillo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/squillo/rate-limits/squillo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/squillo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/squillo/finops/squillo-finops.yml
  title: ''
  type: FinOps
  url: finops/squillo-finops.yml
- group: agent
  href: https://artifacts.apis.io/squillo/agentic-access/squillo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/squillo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/squillo/security/squillo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/squillo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/squillo/authentication/squillo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/squillo-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/squillo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/squillo
- group: company
  title: ''
  type: Website
  url: https://squillo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://squillo.io/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/squillo/refs/heads/main/openapi/squillo-platform-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/squillo/refs/heads/main/json-schema/squillo-workflow-schema.json
- group: design
  title: ''
  type: JSONStructure
  url: https://raw.githubusercontent.com/api-evangelist/squillo/refs/heads/main/json-structure/squillo-workflow-structure.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/squillo/refs/heads/main/json-ld/squillo-context.jsonld
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/squillo/refs/heads/main/rules/squillo-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/squillo/refs/heads/main/vocabulary/squillo-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://squillo.io/rss
- group: build
  title: ''
  type: Integrations
  url: https://squillo.io/partners
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/squillo/aph
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/squillo/r14n
created: '2025-08-19'
description: Squillo is a Software as a Utility (SaaU) platform that enables integration and automation of entire IT systems and human processes in minutes, not months. It provides a low-code/no-code approach to connecting enterprise applications, automating workflows, and orchestrating complex IT processes without traditional development overhead.
examples:
- key_count: 4
  name: Squillo Execute Workflow Example
  slug: squillo-execute-workflow-example
- key_count: 4
  name: Squillo List Workflows Example
  slug: squillo-list-workflows-example
finops:
- has_sources: false
  method: generated
  name: Squillo Finops
  primary_unit: request
  service_category: API
  slug: squillo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/squillo.png
json_schemas:
- name: Squillo Workflow
  property_count: 9
  slug: squillo-workflow
json_structures:
- name: Squillo Workflow Structure
  property_count: 0
  slug: squillo-workflow-structure
jsonld:
- class_count: 17
  name: Squillo Context
  property_count: 7
  slug: squillo-context
layout: provider
modified: '2026-05-19'
name: Squillo
nav: Providers
network: true
overview: 'Squillo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Connectors API, Executions API, Variables API, and 1 more. Tagged areas include Integration Platform, Automation, Workflows, No-Code, and IT Process Automation.


  The Squillo catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Squillo''s developer surface includes authentication, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Squillo Plans Pricing
  plan_count: 3
  slug: squillo-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Squillo Rate Limits
  slug: squillo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Squillo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: squillo-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Squillo API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 1
    info: 0
    warn: 4
  slug: squillo-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 13.2
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.65
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 62.6
    developer_ergonomics: 20.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/squillo/squillo-2026-06-20T194434.png
security:
- kind: authentication
  name: Squillo Authentication
  slug: squillo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Squillo Domain Security
  slug: squillo-domain-security
  summary_line: TLSv1.3
slug: squillo
tags:
- Integration Platform
- Automation
- Workflows
- No-Code
- IT Process Automation
- Software As A Utility
website: https://squillo.io/
---
