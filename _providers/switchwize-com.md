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
    mcp_server: documented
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
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SwitchWize Agentic Access
  operation_count: 11
  slug: switchwize-com-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.switchwize.com/api/v1
  baseurl_source: declared
  description: The compute API from SwitchWize — 1 operation(s) for compute.
  name: SwitchWize Compute API
  slug: switchwize-com-compute-api
- baseURL: https://www.switchwize.com/api/v1
  baseurl_source: declared
  description: The datasets API from SwitchWize — 9 operation(s) for datasets.
  name: SwitchWize Datasets API
  slug: switchwize-com-datasets-api
- baseURL: https://www.switchwize.com/api/v1
  baseurl_source: declared
  description: The SwitchWize Data API API from SwitchWize — 1 operation(s) for switchwize data api.
  name: SwitchWize SwitchWize Data API
  slug: switchwize-com-switchwize-data-api-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/switchwize-com/capabilities/switchwize-com-capability-edges.yml
  title: SwitchWize Business Capability Map
  type: CapabilityMap
  url: capabilities/switchwize-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/switchwize-com/agentic-access/switchwize-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/switchwize-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/switchwize-com/rules/switchwize-com-rules.yml
  title: ''
  type: Spectral
  url: rules/switchwize-com-rules.yml
- group: design
  href: https://artifacts.apis.io/switchwize-com/json-ld/switchwize-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/switchwize-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/switchwize-com/vocabulary/switchwize-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/switchwize-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/switchwize-com/data-model/switchwize-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/switchwize-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.switchwize.com/trust
- group: design
  href: https://artifacts.apis.io/switchwize-com/errors/switchwize-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/switchwize-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/switchwize-com/conformance/switchwize-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/switchwize-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/switchwize-com/llms/switchwize-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/switchwize-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/switchwize-com/mcp/switchwize-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/switchwize-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/switchwize-com/hosts/switchwize-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/switchwize-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/switchwize-com/vendors/switchwize-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/switchwize-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.switchwize.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.switchwize.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.switchwize.com/press
- group: start
  title: ''
  type: Login
  url: https://www.switchwize.com/signin
- group: docs
  title: ''
  type: Documentation
  url: https://www.switchwize.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.switchwize.com/bank-gap-index/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://www.switchwize.com/calculators/travel-rewards-setup
- group: docs
  title: ''
  type: APIReference
  url: https://www.switchwize.com/developers
- group: auth
  href: https://artifacts.apis.io/switchwize-com/authentication/switchwize-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/switchwize-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/switchwize-com/security/switchwize-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/switchwize-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/switchwize-com/security/switchwize-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/switchwize-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://switchwize.com/
created: '2026-11-26'
description: SwitchWize provides a financial decision platform that aggregates and compares rates for savings, mortgages, credit cards, loans, and other banking products. It offers tools such as rate alerts, calculators, and personalized recommendations to help consumers identify better financial options and potentially save thousands of dollars annually. The service is operated by SW Digital Holdings LLC and updates data daily.
image: https://www.switchwize.com/opengraph-image-12gd74?ab0ba531804833a4
json_schemas:
- name: Envelope
  property_count: 7
  slug: switchwize-com-envelope
- name: PostTaxYieldRequest
  property_count: 9
  slug: switchwize-com-post-tax-yield-request
jsonld:
- class_count: 3
  name: Switchwize Com Context
  property_count: 17
  slug: switchwize-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.switchwize.com.
  name: SwitchWize MCP Server
  slug: switchwize-com-mcp-yml
modified: '2026-11-26'
name: SwitchWize
nav: Providers
network: true
overview: 'SwitchWize publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Compute API, Datasets API, and SwitchWize Data API. Tagged areas include Finance, Banking, Rates, Consumer Tools, and Financial Technology.


  The SwitchWize catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SwitchWize''s developer surface includes documentation, changelog, getting-started guide, API reference, authentication, and 20 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: SwitchWize API Rules
  rule_count: 57
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 8
  slug: switchwize-com-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 20.4
      score: 20.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.93
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 39.5
    discoverability: 76.7
    operational_transparency: 14.3
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SwitchWize Authentication
  slug: switchwize-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SwitchWize Domain Security
  slug: switchwize-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SwitchWize Trust Center
  slug: switchwize-com-trust-center
  summary_line: SOC 2, ISO 27001
slug: switchwize-com
tags:
- Finance
- Banking
- Rates
- Consumer Tools
- Financial Technology
website: https://switchwize.com/
---
