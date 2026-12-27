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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Azure Durable Functions Agentic Access
  operation_count: 14
  slug: durable-functions-agentic-access
  summary_line: 14 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://{appName}.azurewebsites.net
  baseurl_source: declared
  description: Durable entity management
  name: Azure Durable Functions Entities API
  slug: durable-functions-entities-api
- baseURL: https://{appName}.azurewebsites.net
  baseurl_source: declared
  description: Orchestration instance management
  name: Azure Durable Functions Orchestrations API
  slug: durable-functions-orchestrations-api
artifact_total: 19
collections:
- collection_type: open
  name: Azure Durable Functions HTTP Entities API
  slug: open-durable-functions-entities-api
- collection_type: open
  name: Azure Durable Functions HTTP API
  slug: open-durable-functions-http-api
- collection_type: open
  name: Azure Durable Functions HTTP Entities Orchestrations API
  slug: open-durable-functions-orchestrations-api
common:
- group: docs
  title: ''
  type: Documentation
  url: https://developer.microsoft.com/
- group: auth
  href: https://artifacts.apis.io/durable-functions/well-known/durable-functions-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/durable-functions-www-security.txt
- group: agent
  href: https://artifacts.apis.io/durable-functions/well-known/durable-functions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/durable-functions-well-known.yml
- group: design
  href: https://artifacts.apis.io/durable-functions/rules/durable-functions-rules.yml
  title: ''
  type: Spectral
  url: rules/durable-functions-rules.yml
- group: design
  href: https://artifacts.apis.io/durable-functions/json-ld/durable-functions-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/durable-functions-context.jsonld
- group: design
  href: https://artifacts.apis.io/durable-functions/vocabulary/durable-functions-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/durable-functions-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/durable-functions/data-model/durable-functions-data-model.yml
  title: ''
  type: DataModel
  url: data-model/durable-functions-data-model.yml
- group: design
  href: https://artifacts.apis.io/durable-functions/errors/durable-functions-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/durable-functions-problem-types.yml
- group: design
  href: https://artifacts.apis.io/durable-functions/conformance/durable-functions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/durable-functions-conformance.yml
- group: agent
  href: https://artifacts.apis.io/durable-functions/llms/durable-functions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/durable-functions-llms.txt
- group: other
  href: https://artifacts.apis.io/durable-functions/hosts/durable-functions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/durable-functions-hosts.yml
- group: other
  href: https://artifacts.apis.io/durable-functions/vendors/durable-functions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/durable-functions-vendors.yml
- group: build
  href: https://artifacts.apis.io/durable-functions/packages/durable-functions-packages.yml
  title: ''
  type: SDKs
  url: packages/durable-functions-packages.yml
- group: build
  href: https://artifacts.apis.io/durable-functions/packages/durable-functions-packages.yml
  title: ''
  type: Packages
  url: packages/durable-functions-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.microsoft.com/privacy?icid=DSM_Footer_Company_Privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/mcpp/blog/marketplace-blog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: commercial
  href: https://artifacts.apis.io/durable-functions/plans/durable-functions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/durable-functions-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/durable-functions/rate-limits/durable-functions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/durable-functions-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/durable-functions/finops/durable-functions-finops.yml
  title: ''
  type: FinOps
  url: finops/durable-functions-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Azure/azure-functions-durable-extension/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Azure/azure-functions-durable-extension/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Azure/azure-functions-durable-extension/blob/dev/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Azure/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Azure/azure-functions-durable-extension/blob/dev/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Azure/azure-functions-durable-extension/blob/dev/LICENSE
- group: agent
  href: https://artifacts.apis.io/durable-functions/agentic-access/durable-functions-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/durable-functions-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/durable-functions/security/durable-functions-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/durable-functions-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/durable-functions/security/durable-functions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/durable-functions-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/durable-functions/authentication/durable-functions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/durable-functions-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://learn.microsoft.com/en-us/azure/azure-functions/durable/durable-functions-overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: other
  title: ''
  type: Repository
  url: https://github.com/Azure/azure-functions-durable-extension
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/Azure/azure-functions-mcp-extension
- group: commercial
  href: https://artifacts.apis.io/durable-functions/terms/durable-functions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/durable-functions-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/durable-functions/data-license/durable-functions-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/durable-functions-data-license.yml
created: '2026-03-27'
description: Azure Durable Functions is a serverless extension for writing stateful workflows and orchestrations in code using Azure Functions. The extension exposes built-in HTTP APIs for managing orchestrations, durable entities, and task hubs.
finops:
- has_sources: false
  method: generated
  name: Azure Durable Functions Finops
  primary_unit: request
  service_category: API
  slug: durable-functions-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/durable-functions.png
json_schemas:
- name: Entity
  property_count: 3
  slug: durable-functions-entity
- name: InstanceStatus
  property_count: 8
  slug: durable-functions-instance-status
- name: PurgeResult
  property_count: 1
  slug: durable-functions-purge-result
- name: StartResponse
  property_count: 8
  slug: durable-functions-start-response
jsonld:
- class_count: 4
  name: Durable Functions Context
  property_count: 20
  slug: durable-functions-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Azure Durable Functions
nav: Providers
network: true
overview: 'Azure Durable Functions publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Entities API and Orchestrations API. Tagged areas include API Composition, Durable Execution, Serverless Orchestration, and Workflows.


  The Azure Durable Functions catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Durable Functions'' developer surface includes documentation, support, engineering blog, getting-started guide, authentication, and 33 more developer resources.'
plans:
- name: Azure Durable Functions Plans Pricing
  plan_count: 3
  slug: durable-functions-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Azure Durable Functions Rate Limits
  slug: durable-functions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Azure Durable Functions API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: durable-functions-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: base
      contribution: 5.41
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.7
  coverage:
    artifact_dirs: 29
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 62.6
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 52.7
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/durable-functions/durable-functions-2026-06-20T180327.png
security:
- kind: authentication
  name: Azure Durable Functions Authentication
  slug: durable-functions-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Azure Durable Functions Domain Security
  slug: durable-functions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Durable Functions Vulnerability Disclosure
  slug: durable-functions-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: durable-functions
tags:
- API Composition
- Durable Execution
- Serverless Orchestration
- Workflows
website: https://learn.microsoft.com/en-us/azure/azure-functions/durable/durable-functions-overview
---
