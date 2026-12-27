---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 3
  name: Overlap Agentic Access
  operation_count: 80
  slug: overlap-agentic-access
  summary_line: 80 operations · 43 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server at https://mcp.overlap.ai/mcp that lets Claude, Codex or any MCP client run Overlap clipping workflows, edit and render clips, draft and approve social posts on th
  name: Overlap MCP
  slug: overlap-mcp
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Agents API from Overlap, for agents.
  name: Overlap Agents API
  slug: overlap-agents-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Analytics API from Overlap, for analytics.
  name: Overlap Analytics API
  slug: overlap-analytics-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Catalog API from Overlap, for catalog.
  name: Overlap Catalog API
  slug: overlap-catalog-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Clip API from Overlap, for clip.
  name: Overlap Clip API
  slug: overlap-clip-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Clip Transcript API from Overlap, for clip transcript.
  name: Overlap Clip Transcript API
  slug: overlap-clip-transcript-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Clippers API from Overlap, for clippers.
  name: Overlap Clippers API
  slug: overlap-clippers-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Clips API from Overlap, for clips.
  name: Overlap Clips API
  slug: overlap-clips-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Companies API from Overlap, for companies.
  name: Overlap Companies API
  slug: overlap-companies-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Confirmations API from Overlap, for confirmations.
  name: Overlap Confirmations API
  slug: overlap-confirmations-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Context API from Overlap, for context.
  name: Overlap Context API
  slug: overlap-context-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Internal API from Overlap, for internal.
  name: Overlap Internal API
  slug: overlap-internal-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Openapi.json API from Overlap, for openapi.json.
  name: Overlap Openapi.json API
  slug: overlap-openapi-json-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Operations API from Overlap, for operations.
  name: Overlap Operations API
  slug: overlap-operations-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Ops API from Overlap, for ops.
  name: Overlap Ops API
  slug: overlap-ops-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Post Analytics API from Overlap, for post analytics.
  name: Overlap Post Analytics API
  slug: overlap-post-analytics-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Posts API from Overlap, for posts.
  name: Overlap Posts API
  slug: overlap-posts-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Render API from Overlap, for render.
  name: Overlap Render API
  slug: overlap-render-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Search API from Overlap, for search.
  name: Overlap Search API
  slug: overlap-search-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Social API from Overlap, for social.
  name: Overlap Social API
  slug: overlap-social-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Trigger Template API from Overlap, for trigger template.
  name: Overlap Trigger Template API
  slug: overlap-trigger-template-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Update Clip API from Overlap, for update clip.
  name: Overlap Update Clip API
  slug: overlap-update-clip-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Workflow API from Overlap, for workflow.
  name: Overlap Workflow API
  slug: overlap-workflow-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Workflow Node Types API from Overlap, for workflow node types.
  name: Overlap Workflow Node Types API
  slug: overlap-workflow-node-types-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Workflow Results API from Overlap, for workflow results.
  name: Overlap Workflow Results API
  slug: overlap-workflow-results-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Workflow Runs API from Overlap, for workflow runs.
  name: Overlap Workflow Runs API
  slug: overlap-workflow-runs-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Workflow Runs:preflight API from Overlap, for workflow runs:preflight.
  name: Overlap Workflow Runs:preflight API
  slug: overlap-workflow-runs-preflight-api
- baseURL: https://api.joinoverlap.com
  baseurl_source: declared
  description: The Workflows API from Overlap, for workflows.
  name: Overlap Workflows API
  slug: overlap-workflows-api
artifact_total: 53
common:
- group: agent
  href: https://artifacts.apis.io/overlap/agentic-access/overlap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/overlap-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/overlap/rate-limits/overlap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/overlap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/overlap/plans/overlap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/overlap-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/overlap/rules/overlap-rules.yml
  title: ''
  type: Spectral
  url: rules/overlap-rules.yml
- group: design
  href: https://artifacts.apis.io/overlap/json-ld/overlap-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/overlap-context.jsonld
- group: design
  href: https://artifacts.apis.io/overlap/vocabulary/overlap-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/overlap-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/overlap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/overlap/data-model/overlap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/overlap-data-model.yml
- group: operate
  href: https://artifacts.apis.io/overlap/changelog/overlap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/overlap-changelog.yml
- group: design
  href: https://artifacts.apis.io/overlap/conventions/overlap-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/overlap-conventions.yml
- group: design
  href: https://artifacts.apis.io/overlap/conventions/overlap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/overlap-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://overlap.ai/terms
- group: auth
  href: https://artifacts.apis.io/overlap/authentication/overlap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/overlap-authentication.yml
- group: auth
  href: https://artifacts.apis.io/overlap/scopes/overlap-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/overlap-scopes.yml
- group: design
  href: https://artifacts.apis.io/overlap/lifecycle/overlap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/overlap-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/overlap/errors/overlap-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/overlap-error-codes.yml
- group: design
  href: https://artifacts.apis.io/overlap/errors/overlap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/overlap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/overlap/conformance/overlap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/overlap-conformance.yml
- group: agent
  href: https://artifacts.apis.io/overlap/llms/overlap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/overlap-llms.txt
- group: other
  href: https://artifacts.apis.io/overlap/a2a/overlap-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/overlap-a2a.yml
- group: build
  href: https://artifacts.apis.io/overlap/mcp/overlap-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/overlap-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/overlap/well-known/overlap-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/overlap-www-security.txt
- group: auth
  href: https://artifacts.apis.io/overlap/well-known/overlap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/overlap-security.txt
- group: agent
  href: https://artifacts.apis.io/overlap/well-known/overlap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/overlap-well-known.yml
- group: other
  href: https://artifacts.apis.io/overlap/hosts/overlap-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/overlap-hosts.yml
- group: build
  href: https://artifacts.apis.io/overlap/integrations/overlap-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/overlap-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/overlap/vendors/overlap-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/overlap-vendors.yml
- group: auth
  href: https://artifacts.apis.io/overlap/security/overlap-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/overlap-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/overlap/security/overlap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overlap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://overlap.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.overlap.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.overlap.ai/api-reference/workflows
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.overlap.ai/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.overlap.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://overlap.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://overlap.ai/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://overlap.ai/terms
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.overlap.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://overlap.ai/blog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://overlap.ai/legal
created: '2026-12-23'
description: Overlap offers an AI‑powered video clipping platform that converts long‑form videos into edited, captioned short clips and runs performance‑priced clipping campaigns on social accounts owned by the customer. The service automates clip selection, editing, approval workflows, publishing and reporting, allowing marketers, advertisers, podcasters, streamers and other content creators to populate their own channels with short‑form content while retaining ownership of accounts and data. Overlap is operated by Vastly, Inc.; developers can trigger clipping workflows, edit and render clips and read social post analytics through its REST API, or connect AI assistants through its remote MCP server.
image: https://overlap.ai/opengraph-image
json_schemas:
- name: ClipPatchRequest
  property_count: 2
  slug: overlap-clip-patch-request
- name: ConfirmationDecision
  property_count: 3
  slug: overlap-confirmation-decision
- name: GetCompaniesCompanyidClipsClipidTranscriptResponse
  property_count: 11
  slug: overlap-get-companies-companyid-clips-clipid-transcript-response
- name: GetCompaniesCompanyidPostsPostidAnalyticsResponse
  property_count: 2
  slug: overlap-get-companies-companyid-posts-postid-analytics-response
- name: GetWorkflowResponse
  property_count: 1
  slug: overlap-get-workflow-response
- name: GetWorkflowResultsResponse
  property_count: 3
  slug: overlap-get-workflow-results-response
- name: InvokeRequest
  property_count: 5
  slug: overlap-invoke-request
- name: PostCompaniesCompanyidFontsRequest
  property_count: 2
  slug: overlap-post-companies-companyid-fonts-request
- name: PostUpdateClipResponse
  property_count: 4
  slug: overlap-post-update-clip-response
- name: ThumbnailPatch
  property_count: 5
  slug: overlap-thumbnail-patch
- name: TranscriptPatchRequest
  property_count: 1
  slug: overlap-transcript-patch-request
- name: WorkflowRequest
  property_count: 5
  slug: overlap-workflow-request
jsonld:
- class_count: 120
  name: Overlap Context
  property_count: 233
  slug: overlap-context
layout: provider
mcp_servers:
- description: 'Remote MCP server for AI video clipping: run Overlap clipping workflows on long videos, edit and render clips, draft social posts on the Social Calendar and compare clip performance, from Claude, Code'
  name: Overlap MCP
  slug: overlap-mcp
modified: '2026-12-23'
name: Overlap
nav: Providers
network: true
overview: 'Overlap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Agents API, Analytics API, Catalog API, and 25 more. Tagged areas include Video Editing, Social Media, Content Automation, Performance Pricing, and Artificial Intelligence.


  The Overlap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Overlap''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 33 more developer resources.'
plans:
- name: Overlap Plans Pricing
  plan_count: 1
  slug: overlap-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Overlap Rate Limits
  slug: overlap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Overlap API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 5
  slug: overlap-rules
scopes:
- name: Overlap Scopes
  scope_count: 3
  slug: overlap-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.87
      facet: regulatory
      mean: 15.1
      score: 40.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.44
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 52.9
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 42.9
      derived: 12
      marker_coverage: 100.0
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Overlap Authentication
  slug: overlap-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Overlap Domain Security
  slug: overlap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Overlap Vulnerability Disclosure
  slug: overlap-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: overlap-clip-a-long-video
  slug: overlap-clip-a-long-video
  url: https://artifacts.apis.io/overlap/skills/overlap-clip-a-long-video.md
- name: overlap-edit-and-render-clip
  slug: overlap-edit-and-render-clip
  url: https://artifacts.apis.io/overlap/skills/overlap-edit-and-render-clip.md
- name: overlap-post-performance
  slug: overlap-post-performance
  url: https://artifacts.apis.io/overlap/skills/overlap-post-performance.md
slug: overlap
tags:
- Video Editing
- Social Media
- Content Automation
- Performance Pricing
- Artificial Intelligence
- Video Clipping
- MCP
website: https://overlap.ai/
---
