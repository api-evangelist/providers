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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://app.machfive.co
  baseurl_source: declared
  description: MachFive Campaigns API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: MachFive Campaigns API
  slug: campaigns-api
- baseURL: https://app.machfive.co
  baseurl_source: declared
  description: MachFive core API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: MachFive core API
  slug: core-api
- baseURL: https://app.machfive.co
  baseurl_source: declared
  description: MachFive generation API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: MachFive generation API
  slug: generation-api
- baseURL: https://app.machfive.co
  baseurl_source: declared
  description: MachFive lists API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: MachFive lists API
  slug: lists-api
- baseURL: https://app.machfive.co
  baseurl_source: declared
  description: MachFive Workspace API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: MachFive Workspace API
  slug: workspace-api
artifact_total: 45
common:
- group: build
  href: https://artifacts.apis.io/machfive-io/integrations/machfive-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/machfive-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/machfive-io/rate-limits/machfive-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/machfive-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/machfive-io/plans/machfive-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/machfive-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/machfive-io/rules/machfive-io-rules.yml
  title: ''
  type: Spectral
  url: rules/machfive-io-rules.yml
- group: design
  href: https://artifacts.apis.io/machfive-io/json-ld/machfive-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/machfive-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/machfive-io/vocabulary/machfive-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/machfive-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/machfive-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/machfive-io/data-model/machfive-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/machfive-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/machfive-io/changelog/machfive-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/machfive-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/machfive-io/conventions/machfive-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/machfive-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/machfive-io/conventions/machfive-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/machfive-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/machfive-io/authentication/machfive-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/machfive-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/machfive-io/scopes/machfive-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/machfive-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/machfive-io/lifecycle/machfive-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/machfive-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/machfive-io/lifecycle/machfive-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/machfive-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/machfive-io/errors/machfive-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/machfive-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/machfive-io/conformance/machfive-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/machfive-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/machfive-io/overlays/machfive-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/machfive-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/machfive-io/llms/machfive-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/machfive-io-llms.txt
- group: build
  href: https://artifacts.apis.io/machfive-io/mcp/machfive-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/machfive-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/machfive-io/mcp/machfive-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/machfive-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/machfive-io/hosts/machfive-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/machfive-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/machfive-io/vendors/machfive-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/machfive-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/machfive-io/packages/machfive-io-packages.yml
  title: ''
  type: SDKs
  url: packages/machfive-io-packages.yml
- group: build
  href: https://artifacts.apis.io/machfive-io/packages/machfive-io-packages.yml
  title: ''
  type: Packages
  url: packages/machfive-io-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.machfive.co/guides/changelog
- group: company
  title: ''
  type: Website
  url: https://machfive.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.machfive.co/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.machfive.co/reference/replies/overview
- group: docs
  title: ''
  type: Documentation
  url: https://help.machfive.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.machfive.co/guides/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.machfive.co/
- group: company
  title: ''
  type: Blog
  url: https://machfive.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://machfive.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.machfive.co/register?plan=free
- group: start
  title: ''
  type: Login
  url: https://app.machfive.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://machfive.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://machfive.co/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/machfiveio/
- group: other
  title: ''
  type: X
  url: https://x.com/MachFiveIO
- group: auth
  href: https://artifacts.apis.io/machfive-io/security/machfive-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/machfive-io-domain-security.yml
created: '2026-12-24'
description: MachFive (MachFive Labs LLC, also styled Mach Five / MachFive AI; formerly at machfive.io, which now redirects to machfive.co) is an AI-driven cold email outbound platform. A customer enters their website and MachFive finds the right prospects, writes each person a unique email using the company's stored Memory, and sends it from connected Google or Microsoft mailboxes with warm-up, an inbox for replies, analytics and CRM hand-off. It publishes a developer guide covering authentication, conventions, errors, rate limits, webhooks and a replies API, and documents connecting AI assistants to MachFive over MCP.
image: https://machfive.co/assets/og-image-2.png
json_schemas:
- name: DeleteApiV1ListsListidResponse
  property_count: 2
  slug: machfive-io-delete-api-v1-lists-listid-response
- name: GetApiV1CampaignsCampaignidBuildStatusResponse
  property_count: 3
  slug: machfive-io-get-api-v1-campaigns-campaignid-build-status-response
- name: GetApiV1CampaignsCampaignidDocumentsResponse
  property_count: 2
  slug: machfive-io-get-api-v1-campaigns-campaignid-documents-response
- name: GetApiV1CampaignsCampaignidSelectionsResponse
  property_count: 3
  slug: machfive-io-get-api-v1-campaigns-campaignid-selections-response
- name: GetApiV1CampaignsResponse
  property_count: 3
  slug: machfive-io-get-api-v1-campaigns-response
- name: GetApiV1CreditsCheckResponse
  property_count: 7
  slug: machfive-io-get-api-v1-credits-check-response
- name: GetApiV1CreditsResponse
  property_count: 7
  slug: machfive-io-get-api-v1-credits-response
- name: GetApiV1ListsListidResponse
  property_count: 6
  slug: machfive-io-get-api-v1-lists-listid-response
- name: GetApiV1ListsResponse
  property_count: 3
  slug: machfive-io-get-api-v1-lists-response
- name: GetApiV1SignaturesResponse
  property_count: 3
  slug: machfive-io-get-api-v1-signatures-response
- name: GetApiV1WorkspaceDocumentsResponse
  property_count: 2
  slug: machfive-io-get-api-v1-workspace-documents-response
- name: GetApiV1WorkspaceResponse
  property_count: 5
  slug: machfive-io-get-api-v1-workspace-response
- name: PatchApiV1CampaignsCampaignidResponse
  property_count: 3
  slug: machfive-io-patch-api-v1-campaigns-campaignid-response
- name: PatchApiV1ListsListidRequest
  property_count: 1
  slug: machfive-io-patch-api-v1-lists-listid-request
- name: PatchApiV1ListsListidResponse
  property_count: 6
  slug: machfive-io-patch-api-v1-lists-listid-response
- name: PostApiV1CampaignsCampaignidBranchRequest
  property_count: 2
  slug: machfive-io-post-api-v1-campaigns-campaignid-branch-request
- name: PostApiV1CampaignsCampaignidGenerateBatchRequest
  property_count: 2
  slug: machfive-io-post-api-v1-campaigns-campaignid-generate-batch-request
- name: PostApiV1CampaignsCampaignidGenerateRequest
  property_count: 2
  slug: machfive-io-post-api-v1-campaigns-campaignid-generate-request
- name: PostApiV1CampaignsCampaignidGenerateResponse
  property_count: 7
  slug: machfive-io-post-api-v1-campaigns-campaignid-generate-response
- name: PostApiV1CampaignsCampaignidPreviewRequest
  property_count: 2
  slug: machfive-io-post-api-v1-campaigns-campaignid-preview-request
- name: PostApiV1CampaignsCampaignidPreviewResponse
  property_count: 10
  slug: machfive-io-post-api-v1-campaigns-campaignid-preview-response
- name: PostApiV1ListsListidResponse
  property_count: 5
  slug: machfive-io-post-api-v1-lists-listid-response
- name: PostApiV1RepliesRequest
  property_count: 2
  slug: machfive-io-post-api-v1-replies-request
- name: PostApiV1RepliesResponse
  property_count: 5
  slug: machfive-io-post-api-v1-replies-response
- name: PostApiV1WorkspaceImportsDocumentResponse
  property_count: 8
  slug: machfive-io-post-api-v1-workspace-imports-document-response
- name: PostApiV1WorkspaceImportsUrlRequest
  property_count: 1
  slug: machfive-io-post-api-v1-workspace-imports-url-request
- name: PostApiV1WorkspaceImportsUrlResponse
  property_count: 7
  slug: machfive-io-post-api-v1-workspace-imports-url-response
- name: PostApiV1WorkspaceRegenerateResponse
  property_count: 4
  slug: machfive-io-post-api-v1-workspace-regenerate-response
- name: PutApiV1WorkspaceDetailsRequest
  property_count: 2
  slug: machfive-io-put-api-v1-workspace-details-request
jsonld:
- class_count: 38
  name: Machfive Io Context
  property_count: 78
  slug: machfive-io-context
layout: provider
mcp_servers:
- description: MachFive's own hosted remote MCP server (Streamable HTTP). It lets an AI assistant list campaigns, generate personalized cold email sequences for one lead or a batch, poll batch lists and export the r
  name: MachFive MCP Server
  slug: machfive-mcp-server
modified: '2026-12-24'
name: MachFive
nav: Providers
network: true
overview: 'MachFive is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Campaigns API, core API, generation API, and 2 more. Tagged areas include Company, Cold Email, Sales Outreach, Lead Generation, and Email Marketing.


  The MachFive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MachFive''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, support, engineering blog, and 34 more developer resources.'
plans:
- name: MachFive Plans Pricing
  plan_count: 6
  slug: machfive-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: MachFive Rate Limits
  slug: machfive-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: MachFive API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: machfive-io-rules
scopes:
- name: MachFive Scopes
  scope_count: 10
  slug: machfive-io-scopes
  summary_line: 10 scopes
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 50.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.8
  coverage:
    artifact_dirs: 27
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 64.5
    discoverability: 80.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MachFive Authentication
  slug: machfive-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MachFive Domain Security
  slug: machfive-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: machfive-batch-generate-and-export
  slug: machfive-io-batch-generate-and-export
  url: https://artifacts.apis.io/machfive-io/skills/machfive-io-batch-generate-and-export.md
- name: machfive-generate-a-sequence-for-one-lead
  slug: machfive-io-generate-a-sequence-for-one-lead
  url: https://artifacts.apis.io/machfive-io/skills/machfive-io-generate-a-sequence-for-one-lead.md
- name: machfive-io-generate-campaign
  slug: machfive-io-generate-campaign
  url: https://artifacts.apis.io/machfive-io/skills/machfive-io-generate-campaign.md
slug: machfive-io
tags:
- Company
- Cold Email
- Sales Outreach
- Lead Generation
- Email Marketing
- Artificial Intelligence
- MCP
website: https://machfive.co/
---
