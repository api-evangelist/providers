---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Parsewise Agentic Access
  operation_count: 74
  slug: parsewise-agentic-access
  summary_line: 74 operations · 41 acting
api_count: 1
apis:
- description: 'Hosted remote MCP server (streamable HTTP) exposing the core Parsewise extraction workflows as tools: create projects, upload documents, define and launch extraction agents, cancel agent pipelines and'
  name: Parsewise MCP Server
  slug: parsewise-mcp
- baseURL: https://api.parsewise.ai/api/v1
  baseurl_source: declared
  description: The Agents API from Parsewise, for agents.
  name: Parsewise Agents API
  slug: parsewise-agents-api
- baseURL: https://api.parsewise.ai/api/v1
  baseurl_source: declared
  description: The Dimensions API from Parsewise, for dimensions.
  name: Parsewise Dimensions API
  slug: parsewise-dimensions-api
- baseURL: https://api.parsewise.ai/api/v1
  baseurl_source: declared
  description: The Documents API from Parsewise, for documents.
  name: Parsewise Documents API
  slug: parsewise-documents-api
- baseURL: https://api.parsewise.ai/api/v1
  baseurl_source: declared
  description: The Extract API from Parsewise, for extract.
  name: Parsewise Extract API
  slug: parsewise-extract-api
- baseURL: https://api.parsewise.ai/api/v1
  baseurl_source: declared
  description: The Extractions API from Parsewise, for extractions.
  name: Parsewise Extractions API
  slug: parsewise-extractions-api
- baseURL: https://api.parsewise.ai/api/v1
  baseurl_source: declared
  description: The File Edit API from Parsewise, for file edit.
  name: Parsewise File Edit API
  slug: parsewise-file-edit-api
- baseURL: https://api.parsewise.ai/api/v1
  baseurl_source: declared
  description: The Projects API from Parsewise, for projects.
  name: Parsewise Projects API
  slug: parsewise-projects-api
- baseURL: https://api.parsewise.ai/api/v1
  baseurl_source: declared
  description: The Results API from Parsewise, for results.
  name: Parsewise Results API
  slug: parsewise-results-api
- baseURL: https://api.parsewise.ai/api/v1
  baseurl_source: declared
  description: The Tags API from Parsewise, for tags.
  name: Parsewise Tags API
  slug: parsewise-tags-api
- baseURL: https://api.parsewise.ai/api/v1
  baseurl_source: declared
  description: The Webhooks API from Parsewise, for webhooks.
  name: Parsewise Webhooks API
  slug: parsewise-webhooks-api
- baseURL: https://api.parsewise.ai/api/v1
  baseurl_source: declared
  description: The Workflows API from Parsewise, for workflows.
  name: Parsewise Workflows API
  slug: parsewise-workflows-api
artifact_total: 32
asyncapis:
- description: ''
  name: Parsewise Webhooks
  slug: parsewise-webhooks
common:
- group: design
  href: https://artifacts.apis.io/parsewise/asyncapi/parsewise-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/parsewise-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/parsewise/agentic-access/parsewise-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parsewise-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/parsewise/plans/parsewise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parsewise-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/parsewise/rules/parsewise-rules.yml
  title: ''
  type: Spectral
  url: rules/parsewise-rules.yml
- group: design
  href: https://artifacts.apis.io/parsewise/json-ld/parsewise-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parsewise-context.jsonld
- group: design
  href: https://artifacts.apis.io/parsewise/vocabulary/parsewise-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parsewise-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/parsewise/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/parsewise/data-model/parsewise-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parsewise-data-model.yml
- group: design
  href: https://artifacts.apis.io/parsewise/conventions/parsewise-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parsewise-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.parsewise.ai/
- group: auth
  href: https://artifacts.apis.io/parsewise/security/parsewise-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/parsewise-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/parsewise/scopes/parsewise-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/parsewise-scopes.yml
- group: design
  href: https://artifacts.apis.io/parsewise/errors/parsewise-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parsewise-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parsewise/conformance/parsewise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parsewise-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parsewise/llms/parsewise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parsewise-llms.txt
- group: build
  href: https://artifacts.apis.io/parsewise/mcp/parsewise-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/parsewise-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/parsewise/mcp/parsewise-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parsewise-mcp.yml
- group: agent
  href: https://artifacts.apis.io/parsewise/well-known/parsewise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parsewise-well-known.yml
- group: other
  href: https://artifacts.apis.io/parsewise/hosts/parsewise-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/parsewise-hosts.yml
- group: other
  href: https://artifacts.apis.io/parsewise/vendors/parsewise-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/parsewise-vendors.yml
- group: build
  href: https://artifacts.apis.io/parsewise/packages/parsewise-packages.yml
  title: ''
  type: SDKs
  url: packages/parsewise-packages.yml
- group: build
  href: https://artifacts.apis.io/parsewise/packages/parsewise-packages.yml
  title: ''
  type: Packages
  url: packages/parsewise-packages.yml
- group: auth
  href: https://artifacts.apis.io/parsewise/authentication/parsewise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parsewise-authentication.yml
- group: auth
  href: https://artifacts.apis.io/parsewise/security/parsewise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parsewise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parsewise.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parsewise.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.parsewise.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.parsewise.ai/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.parsewise.ai/blog
- group: start
  title: ''
  type: Login
  url: https://app.parsewise.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.parsewise.ai/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://www.parsewise.ai/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parsewise.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parsewise.ai/terms-and-conditions
- group: company
  title: ''
  type: Newsroom
  url: https://www.parsewise.ai/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parsewise
- group: operate
  title: ''
  type: Support
  url: mailto:support@parsewise.ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.parsewise.ai/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://parsewise.ai/llms.txt
created: '2026-12-23'
description: Parsewise provides an AI platform for commercial insurance that automates underwriting, claims and portfolio workflows for insurers, MGAs and brokers. The system prepares submissions, checks policies, reviews complex claims and delivers analytics, linking every finding to its source document.
image: https://docs.parsewise.ai/assets/images/parsewise-mark.svg
json_schemas:
- name: Document
  property_count: 15
  slug: parsewise-document
- name: PatchedV1AgentRequest
  property_count: 16
  slug: parsewise-patched-v1-agent-request
- name: TopicInstance
  property_count: 25
  slug: parsewise-topic-instance
- name: V1AgentRequest
  property_count: 16
  slug: parsewise-v1-agent-request
- name: V1ResultDetailResponse
  property_count: 20
  slug: parsewise-v1-result-detail-response
- name: V1WorkflowRun
  property_count: 17
  slug: parsewise-v1-workflow-run
jsonld:
- class_count: 120
  name: Parsewise Context
  property_count: 227
  slug: parsewise-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.parsewise.ai over streamable HTTP requiring OAuth.
  name: Parsewise MCP Server
  slug: parsewise-mcp-server
modified: '2026-12-23'
name: Parsewise
nav: Providers
network: true
overview: 'Parsewise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Agents API, Dimensions API, Documents API, and 9 more. Tagged areas include Insurance, Underwriting, Claims, Portfolio Analytics, and Artificial Intelligence.


  The Parsewise catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Parsewise''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 32 more developer resources.'
plans:
- name: Parsewise Plans Pricing
  plan_count: 2
  slug: parsewise-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Parsewise Rate Limits
  slug: parsewise-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Parsewise API Rules
  rule_count: 47
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 9
  slug: parsewise-rules
scopes:
- name: Parsewise Scopes
  scope_count: 5
  slug: parsewise-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 16.6
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.99
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 71.0
    developer_ergonomics: 55.2
    discoverability: 76.7
    operational_transparency: 11.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Parsewise Authentication
  slug: parsewise-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Parsewise Domain Security
  slug: parsewise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Parsewise Trust Center
  slug: parsewise-trust-center
  summary_line: SOC 2 Type 2, GDPR
skill_count: 3
skills:
- name: parsewise-extract-from-document-package
  slug: parsewise-extract-from-document-package
  url: https://artifacts.apis.io/parsewise/skills/parsewise-extract-from-document-package.md
- name: parsewise-schema-extract
  slug: parsewise-schema-extract
  url: https://artifacts.apis.io/parsewise/skills/parsewise-schema-extract.md
- name: parsewise-webhook-subscription
  slug: parsewise-webhook-subscription
  url: https://artifacts.apis.io/parsewise/skills/parsewise-webhook-subscription.md
slug: parsewise
tags:
- Insurance
- Underwriting
- Claims
- Portfolio Analytics
- Artificial Intelligence
- Brokerage
- MGAs
website: https://parsewise.ai
---
