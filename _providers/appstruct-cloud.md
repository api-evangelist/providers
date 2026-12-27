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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: AppStruct Agentic Access
  operation_count: 46
  slug: appstruct-cloud-agentic-access
  summary_line: 46 operations · 21 acting
api_count: 5
apis:
- baseURL: https://api.appstruct.cloud
  baseurl_source: declared
  description: The Analytics API from AppStruct, for analytics.
  name: AppStruct Analytics API
  slug: appstruct-cloud-analytics-api
- baseURL: https://api.appstruct.cloud
  baseurl_source: declared
  description: The Channels API from AppStruct, for channels.
  name: AppStruct Channels API
  slug: appstruct-cloud-channels-api
- baseURL: https://api.appstruct.ai
  baseurl_source: declared
  description: The Checks API from AppStruct, for checks.
  name: AppStruct Checks API
  slug: appstruct-cloud-checks-api
- baseURL: https://api.appstruct.cloud
  baseurl_source: declared
  description: Finding documents, reading their contents, and creating new ones
  name: AppStruct Documents API
  slug: appstruct-cloud-documents-api
- baseURL: https://api.appstruct.cloud
  baseurl_source: declared
  description: The Media API from AppStruct, for media.
  name: AppStruct Media API
  slug: appstruct-cloud-media-api
- baseURL: https://api.appstruct.cloud
  baseurl_source: declared
  description: The Posts API from AppStruct, for posts.
  name: AppStruct Posts API
  slug: appstruct-cloud-posts-api
- baseURL: https://api.appstruct.cloud
  baseurl_source: declared
  description: Finding presentations, reading what is on their slides, and creating new ones
  name: AppStruct Presentations API
  slug: appstruct-cloud-presentations-api
- baseURL: https://api.appstruct.cloud
  baseurl_source: declared
  description: The Publishing API from AppStruct, for publishing.
  name: AppStruct Publishing API
  slug: appstruct-cloud-publishing-api
- baseURL: https://api.appstruct.ai
  baseurl_source: declared
  description: The Reports API from AppStruct, for reports.
  name: AppStruct Reports API
  slug: appstruct-cloud-reports-api
- baseURL: https://api.appstruct.ai
  baseurl_source: declared
  description: The Sites API from AppStruct, for sites.
  name: AppStruct Sites API
  slug: appstruct-cloud-sites-api
- baseURL: https://api.appstruct.cloud
  baseurl_source: declared
  description: Discovery, structure and formatting
  name: AppStruct Spreadsheets API
  slug: appstruct-cloud-spreadsheets-api
- baseURL: https://api.appstruct.cloud
  baseurl_source: declared
  description: Reading and writing cells
  name: AppStruct Values API
  slug: appstruct-cloud-values-api
- baseURL: https://api.appstruct.ai
  baseurl_source: declared
  description: The Drafts API from AppStruct, for drafts.
  name: AppStruct Drafts API
  slug: appstruct-cloud-drafts-api
- baseURL: https://api.appstruct.cloud
  baseurl_source: declared
  description: Changing the text of a document that already exists
  name: AppStruct Editing API
  slug: appstruct-cloud-editing-api
artifact_total: 40
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://api.appstruct.cloud/v1/docs/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://api.appstruct.cloud/v1/sheets/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://api.appstruct.cloud/v1/slides/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://api.appstruct.ai/v1/social/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://api.appstruct.cloud/v1/seo/mcp
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.appstruct.cloud{{pathname}}
- group: agent
  href: https://artifacts.apis.io/appstruct-cloud/agentic-access/appstruct-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appstruct-cloud-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/appstruct-cloud/rate-limits/appstruct-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appstruct-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/appstruct-cloud/plans/appstruct-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appstruct-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/appstruct-cloud/rules/appstruct-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/appstruct-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/appstruct-cloud/json-ld/appstruct-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/appstruct-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/appstruct-cloud/vocabulary/appstruct-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/appstruct-cloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/appstruct-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/appstruct-cloud/data-model/appstruct-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appstruct-cloud-data-model.yml
- group: design
  href: https://artifacts.apis.io/appstruct-cloud/conventions/appstruct-cloud-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/appstruct-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/appstruct-cloud/conventions/appstruct-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appstruct-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/appstruct-cloud/lifecycle/appstruct-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appstruct-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/appstruct-cloud/errors/appstruct-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appstruct-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appstruct-cloud/conformance/appstruct-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appstruct-cloud-conformance.yml
- group: build
  href: https://artifacts.apis.io/appstruct-cloud/mcp/appstruct-cloud-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/appstruct-cloud-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/appstruct-cloud/hosts/appstruct-cloud-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/appstruct-cloud-hosts.yml
- group: build
  href: https://artifacts.apis.io/appstruct-cloud/integrations/appstruct-cloud-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/appstruct-cloud-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/appstruct-cloud/vendors/appstruct-cloud-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/appstruct-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/appstruct-cloud/packages/appstruct-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/appstruct-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/appstruct-cloud/packages/appstruct-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/appstruct-cloud-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.appstruct.ai/
- group: company
  title: ''
  type: Website
  url: https://appstruct.ai/
- group: auth
  href: https://artifacts.apis.io/appstruct-cloud/authentication/appstruct-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appstruct-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/appstruct-cloud/security/appstruct-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appstruct-cloud-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.appstruct.cloud/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.appstruct.cloud/docs/integrations/api-and-mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.appstruct.cloud/docs/workspace/first-steps
- group: company
  title: ''
  type: Blog
  url: https://blog.appstruct.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://appstruct.ai/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://roadmap.appstruct.cloud
- group: start
  title: ''
  type: SignUp
  url: https://appstruct.ai/signup
- group: start
  title: ''
  type: Login
  url: https://appstruct.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appstruct.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appstruct.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AppStructAI
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/vladimir-44-s-team/appstruct-social-api/collection/vfvffrb/appstruct-social-read-only-api-starter
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/mPNmzwTCe2
- group: build
  title: ''
  type: Integrations
  url: https://appstruct.ai/integrations/mcp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://appstruct.ai/privacy-policy
created: '2026-12-24'
description: AppStruct (AppStruct Services Inc) makes a visual no-code app builder and a collaborative workspace suite (Drive, Docs, Sheets, Slides, Board, Meet, Calendar, Chat, CRM, Social and SEO). Its Docs, Sheets, Slides, Social and SEO products each publish a REST API with an OpenAPI document and a matching remote Model Context Protocol server, authenticated with scoped, product-specific API keys, so scripts and AI assistants can read and edit documents, spreadsheets and presentations, prepare and schedule social posts, and work with SEO audit evidence.
image: https://appstruct.ai/appstruct-social-preview.jpg
json_schemas:
- name: BatchUpdateRequest
  property_count: 4
  slug: appstruct-cloud-batch-update-request
- name: BatchUpdateResponse
  property_count: 3
  slug: appstruct-cloud-batch-update-response
- name: DocumentList
  property_count: 2
  slug: appstruct-cloud-document-list
- name: Document
  property_count: 9
  slug: appstruct-cloud-document
- name: Presentation
  property_count: 12
  slug: appstruct-cloud-presentation
- name: Slide
  property_count: 9
  slug: appstruct-cloud-slide
- name: SlideSpec
  property_count: 7
  slug: appstruct-cloud-slide-spec
- name: WriteControl
  property_count: 1
  slug: appstruct-cloud-write-control
jsonld:
- class_count: 31
  name: Appstruct Cloud Context
  property_count: 65
  slug: appstruct-cloud-context
layout: provider
mcp_servers:
- description: ''
  name: AppStruct MCP Server
  slug: mcp
- description: ''
  name: AppStruct MCP Server
  slug: mcp-2
- description: ''
  name: AppStruct MCP Server
  slug: mcp-3
- description: ''
  name: AppStruct MCP Server
  slug: mcp-4
- description: ''
  name: AppStruct MCP Server
  slug: mcp-5
modified: '2026-12-24'
name: AppStruct
nav: Providers
network: true
overview: 'AppStruct publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Analytics API, Channels API, Checks API, and 11 more. Tagged areas include App Builder, No-Code, Workspace, Documents, and Spreadsheets.


  The AppStruct catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AppStruct''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 37 more developer resources.'
plans:
- name: AppStruct Plans Pricing
  plan_count: 4
  slug: appstruct-cloud-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 13
  name: AppStruct Rate Limits
  slug: appstruct-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: AppStruct API Rules
  rule_count: 55
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 6
  slug: appstruct-cloud-rules
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.18
  coverage:
    artifact_dirs: 24
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.3
    developer_ergonomics: 69.2
    discoverability: 73.3
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 64.3
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AppStruct Authentication
  slug: appstruct-cloud-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: AppStruct Domain Security
  slug: appstruct-cloud-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 6
skills:
- name: appstruct-cloud-documents-workflow
  slug: appstruct-cloud-documents-workflow
  url: https://artifacts.apis.io/appstruct-cloud/skills/appstruct-cloud-documents-workflow.md
- name: appstruct-cloud-edit-document
  slug: appstruct-cloud-edit-document
  url: https://artifacts.apis.io/appstruct-cloud/skills/appstruct-cloud-edit-document.md
- name: appstruct-cloud-edit-presentation
  slug: appstruct-cloud-edit-presentation
  url: https://artifacts.apis.io/appstruct-cloud/skills/appstruct-cloud-edit-presentation.md
- name: appstruct-cloud-media-upload-and-list
  slug: appstruct-cloud-media-upload-and-list
  url: https://artifacts.apis.io/appstruct-cloud/skills/appstruct-cloud-media-upload-and-list.md
- name: appstruct-cloud-schedule-social-post
  slug: appstruct-cloud-schedule-social-post
  url: https://artifacts.apis.io/appstruct-cloud/skills/appstruct-cloud-schedule-social-post.md
- name: appstruct-cloud-start-and-monitor-check
  slug: appstruct-cloud-start-and-monitor-check
  url: https://artifacts.apis.io/appstruct-cloud/skills/appstruct-cloud-start-and-monitor-check.md
slug: appstruct-cloud
tags:
- App Builder
- No-Code
- Workspace
- Documents
- Spreadsheets
- Presentations
- Social Media
- SEO
- MCP
website: https://appstruct.ai/
---
