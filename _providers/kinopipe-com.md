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
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: KinoPipe Agentic Access
  operation_count: 5
  slug: kinopipe-com-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://kinopipe.com
  baseurl_source: declared
  description: The Jobs API from KinoPipe — 2 operation(s) for jobs.
  name: KinoPipe Jobs API
  slug: kinopipe-com-jobs-api
- baseURL: https://kinopipe.com
  baseurl_source: declared
  description: The Tools API from KinoPipe — 1 operation(s) for tools.
  name: KinoPipe Tools API
  slug: kinopipe-com-tools-api
- baseURL: https://kinopipe.com
  baseurl_source: declared
  description: The Uploads API from KinoPipe — 1 operation(s) for uploads.
  name: KinoPipe Uploads API
  slug: kinopipe-com-uploads-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/kinopipe-com/capabilities/kinopipe-com-capability-edges.yml
  title: KinoPipe Business Capability Map
  type: CapabilityMap
  url: capabilities/kinopipe-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kinopipe-com/agentic-access/kinopipe-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kinopipe-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kinopipe-com/plans/kinopipe-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kinopipe-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kinopipe-com/rules/kinopipe-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kinopipe-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kinopipe-com/json-ld/kinopipe-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kinopipe-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kinopipe-com/vocabulary/kinopipe-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kinopipe-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kinopipe-com/data-model/kinopipe-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kinopipe-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kinopipe-com/conventions/kinopipe-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kinopipe-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/kinopipe-com/conventions/kinopipe-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kinopipe-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/kinopipe-com/errors/kinopipe-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kinopipe-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kinopipe-com/conformance/kinopipe-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kinopipe-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kinopipe-com/llms/kinopipe-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kinopipe-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kinopipe-com/mcp/kinopipe-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kinopipe-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kinopipe-com/well-known/kinopipe-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kinopipe-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kinopipe-com/hosts/kinopipe-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kinopipe-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kinopipe-com/vendors/kinopipe-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kinopipe-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kinopipe.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kinopipe.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kinopipe.com/pricing
- group: start
  title: ''
  type: Login
  url: https://kinopipe.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nicolascoutureau
- group: docs
  title: ''
  type: APIReference
  url: https://kinopipe.com/docs
- group: auth
  href: https://artifacts.apis.io/kinopipe-com/authentication/kinopipe-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kinopipe-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kinopipe-com/security/kinopipe-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kinopipe-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kinopipe.com/
created: '2026-11-13'
description: KinoPipe provides video editing for AI agents via a REST API and MCP server. It offers typed tools to trim, resize, caption, compress, convert, merge and more, powered by FFmpeg with nine workers. Free tier includes 100 credits, no credit card required, and the platform emphasizes developer-friendly documentation and open-source SDKs.
image: https://kinopipe.com/og.png
json_schemas:
- name: AcceptedJob
  property_count: 4
  slug: kinopipe-com-accepted-job
- name: DirectUploadRequest
  property_count: 3
  slug: kinopipe-com-direct-upload-request
- name: DirectUploadResponse
  property_count: 2
  slug: kinopipe-com-direct-upload-response
- name: JobRequest
  property_count: 6
  slug: kinopipe-com-job-request
- name: JobStatus
  property_count: 3
  slug: kinopipe-com-job-status
- name: ToolRequest
  property_count: 4
  slug: kinopipe-com-tool-request
jsonld:
- class_count: 26
  name: Kinopipe Com Context
  property_count: 57
  slug: kinopipe-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at kinopipe.com requiring OAuth.
  name: KinoPipe MCP Server
  slug: kinopipe-com-mcp-yml
modified: '2026-11-13'
name: KinoPipe
nav: Providers
network: true
overview: 'KinoPipe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Jobs API, Tools API, and Uploads API. Tagged areas include Video Editing, Artificial Intelligence, REST API, MCP, and Open Source.


  The KinoPipe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KinoPipe''s developer surface includes pricing, API reference, authentication, and 22 more developer resources.'
plans:
- name: KinoPipe Plans Pricing
  plan_count: 5
  slug: kinopipe-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: KinoPipe API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: kinopipe-com-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.84
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 69.7
    developer_ergonomics: 18.6
    discoverability: 85.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kinopipe-com/kinopipe-com-2026-12-08T222833.png
security:
- kind: authentication
  name: KinoPipe Authentication
  slug: kinopipe-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: KinoPipe Domain Security
  slug: kinopipe-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kinopipe-com
tags:
- Video Editing
- Artificial Intelligence
- REST API
- MCP
- Open Source
- Company
website: https://kinopipe.com/
---
