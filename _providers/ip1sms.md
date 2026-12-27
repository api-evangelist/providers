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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: iP.1 Agentic Access
  operation_count: 45
  slug: ip1sms-agentic-access
  summary_line: 45 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.ip1.net/v3
  baseurl_source: declared
  description: 'RESTful API from iP.1 Networks AB for sending and managing RCS (Rich Communication Services) business messages through the iP.1 platform at api.ip1.net/v3. Published by the provider as an OpenAPI 3.1 '
  name: RCS API
  slug: rcs-api
- baseURL: https://api.ip1sms.com
  baseurl_source: declared
  description: iP.1 SMS API for sending and tracking SMS batches, conversations, landing pages and account resources. Contract generated from the public documentation by API Evangelist (2026-11-16); not the provider
  name: iP1 SMS API
  slug: ip1sms-api
artifact_total: 20
common:
- group: build
  href: https://artifacts.apis.io/ip1sms/mcp/ip1sms-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ip1sms-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ip1sms/mcp/ip1sms-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ip1sms-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ip1sms/agentic-access/ip1sms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ip1sms-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ip1sms/errors/ip1sms-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ip1sms-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/ip1sms/llms/ip1sms-rcs-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ip1sms-rcs-api-llms.txt
- group: start
  title: ''
  type: Sandbox
  url: https://ip1sms.com/sms-api/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ip1sms.com/avtal/integritetspolicy
- group: design
  href: https://artifacts.apis.io/ip1sms/rules/ip1sms-rules.yml
  title: ''
  type: Spectral
  url: rules/ip1sms-rules.yml
- group: design
  href: https://artifacts.apis.io/ip1sms/json-ld/ip1sms-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ip1sms-context.jsonld
- group: design
  href: https://artifacts.apis.io/ip1sms/vocabulary/ip1sms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ip1sms-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ip1sms/data-model/ip1sms-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ip1sms-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ip1sms/authentication/ip1sms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ip1sms-authentication.yml
- group: design
  href: https://artifacts.apis.io/ip1sms/conformance/ip1sms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ip1sms-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ip1sms/llms/ip1sms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ip1sms-llms.txt
- group: agent
  href: https://artifacts.apis.io/ip1sms/well-known/ip1sms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ip1sms-well-known.yml
- group: other
  href: https://artifacts.apis.io/ip1sms/hosts/ip1sms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ip1sms-hosts.yml
- group: other
  href: https://artifacts.apis.io/ip1sms/vendors/ip1sms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ip1sms-vendors.yml
- group: build
  href: https://artifacts.apis.io/ip1sms/packages/ip1sms-packages.yml
  title: ''
  type: SDKs
  url: packages/ip1sms-packages.yml
- group: build
  href: https://artifacts.apis.io/ip1sms/packages/ip1sms-packages.yml
  title: ''
  type: Packages
  url: packages/ip1sms-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ip1sms.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ip1sms.com/en/developer/
- group: company
  title: ''
  type: Blog
  url: https://ip1sms.com/en/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ip1sms.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iP1SMS
- group: auth
  href: https://artifacts.apis.io/ip1sms/security/ip1sms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ip1sms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ip1sms.com/
created: '2026-11-16'
description: iP1 SMS provides smart SMS services for businesses, offering a gateway, web SMS, Outlook integration, bulk messaging, surveys, and RCS capabilities. Their platform supports secure multi‑factor authentication via SMS and integrates with Microsoft Outlook and other software, targeting enterprise communication needs.
image: https://ip1sms.com/wp-content/uploads/2025/04/sms-fran-datorn-nar-fram-pa-riktigt.png
json_schemas:
- name: BundleRequest
  property_count: 17
  slug: ip1sms-bundle-request
- name: Bundle
  property_count: 14
  slug: ip1sms-bundle
- name: ConversationRequest
  property_count: 15
  slug: ip1sms-conversation-request
- name: GetApiMeChildrenChildResponse
  property_count: 7
  slug: ip1sms-get-api-me-children-child-response
- name: GetApiMeChildrenResponse
  property_count: 7
  slug: ip1sms-get-api-me-children-response
- name: GetV2BatchesResponse
  property_count: 16
  slug: ip1sms-get-v2-batches-response
- name: GetV2BatchesResponse2
  property_count: 16
  slug: ip1sms-get-v2-batches-response2
- name: GetV2ConversationsParticipantResponse
  property_count: 17
  slug: ip1sms-get-v2-conversations-participant-response
- name: GetV2LandingsResponse
  property_count: 7
  slug: ip1sms-get-v2-landings-response
- name: MessageRequest
  property_count: 11
  slug: ip1sms-message-request
- name: RegisteredAgent
  property_count: 16
  slug: ip1sms-registered-agent
- name: Suggestion
  property_count: 16
  slug: ip1sms-suggestion
jsonld:
- class_count: 34
  name: Ip1Sms Context
  property_count: 51
  slug: ip1sms-context
layout: provider
mcp_servers:
- description: Remote MCP server at developer.ip1sms.com; 3 tools listed.
  name: iP.1 REST API v2 Docs MCP Server
  slug: ip-1-rest-api-v2-docs-mcp-server
modified: '2026-12-03'
name: iP.1
nav: Providers
network: true
overview: 'iP.1 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: RCS API and iP1 SMS API. Tagged areas include Company, SMS, Communications, Enterprise, and Integration.


  The iP.1 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  iP.1''s developer surface includes sandbox, authentication, engineering blog, documentation, and 22 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: iP.1 API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 9
  slug: ip1sms-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.12
      facet: regulatory
      mean: 20.4
      score: 12.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.3
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 50.1
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 50.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ip1sms/ip1sms-2026-12-08T221203.png
security:
- kind: authentication
  name: iP.1 Authentication
  slug: ip1sms-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: iP.1 Domain Security
  slug: ip1sms-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ip1sms
tags:
- Company
- SMS
- Communications
- Enterprise
- Integration
website: https://ip1sms.com/
---
