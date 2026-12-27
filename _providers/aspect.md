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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 2
  name: Aspect Agentic Access
  operation_count: 104
  slug: aspect-agentic-access
  summary_line: 104 operations · 60 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The API Keys API from Aspect, for api keys.
  name: Aspect API Keys API
  slug: aspect-api-keys-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Assets API from Aspect, for assets.
  name: Aspect Assets API
  slug: aspect-assets-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Attachments API from Aspect, for attachments.
  name: Aspect Attachments API
  slug: aspect-attachments-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Canvases API from Aspect, for canvases.
  name: Aspect Canvases API
  slug: aspect-canvases-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Collections API from Aspect, for collections.
  name: Aspect Collections API
  slug: aspect-collections-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Comments API from Aspect, for comments.
  name: Aspect Comments API
  slug: aspect-comments-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Directories API from Aspect, for directories.
  name: Aspect Directories API
  slug: aspect-directories-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Filesystem Items API from Aspect, for filesystem items.
  name: Aspect Filesystem Items API
  slug: aspect-filesystem-items-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Metadata API from Aspect, for metadata.
  name: Aspect Metadata API
  slug: aspect-metadata-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Search API from Aspect, for search.
  name: Aspect Search API
  slug: aspect-search-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Share Templates API from Aspect, for share templates.
  name: Aspect Share Templates API
  slug: aspect-share-templates-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Shares API from Aspect, for shares.
  name: Aspect Shares API
  slug: aspect-shares-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Teams API from Aspect, for teams.
  name: Aspect Teams API
  slug: aspect-teams-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Transcription API from Aspect, for transcription.
  name: Aspect Transcription API
  slug: aspect-transcription-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Users API from Aspect, for users.
  name: Aspect Users API
  slug: aspect-users-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Watermarks API from Aspect, for watermarks.
  name: Aspect Watermarks API
  slug: aspect-watermarks-api
- baseURL: https://api.aspect.inc
  baseurl_source: declared
  description: The Workspaces API from Aspect, for workspaces.
  name: Aspect Workspaces API
  slug: aspect-workspaces-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/aspect/agentic-access/aspect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aspect-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/aspect/plans/aspect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aspect-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aspect/rules/aspect-rules.yml
  title: ''
  type: Spectral
  url: rules/aspect-rules.yml
- group: design
  href: https://artifacts.apis.io/aspect/json-ld/aspect-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aspect-context.jsonld
- group: design
  href: https://artifacts.apis.io/aspect/vocabulary/aspect-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aspect-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aspect/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aspect/data-model/aspect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aspect-data-model.yml
- group: build
  href: https://artifacts.apis.io/aspect/cli/aspect-cli.yml
  title: ''
  type: CLI
  url: cli/aspect-cli.yml
- group: operate
  href: https://artifacts.apis.io/aspect/changelog/aspect-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aspect-changelog.yml
- group: design
  href: https://artifacts.apis.io/aspect/conventions/aspect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aspect-conventions.yml
- group: operate
  href: https://artifacts.apis.io/aspect/lifecycle/aspect-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/aspect-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aspect/lifecycle/aspect-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aspect-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aspect/errors/aspect-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aspect-error-codes.yml
- group: design
  href: https://artifacts.apis.io/aspect/errors/aspect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aspect-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aspect/conformance/aspect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aspect-conformance.yml
- group: other
  href: https://artifacts.apis.io/aspect/overlays/aspect-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aspect-agent-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/aspect/llms/aspect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aspect-llms.txt
- group: agent
  href: https://artifacts.apis.io/aspect/llms/aspect-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aspect-docs-llms.txt
- group: other
  href: https://artifacts.apis.io/aspect/a2a/aspect-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aspect-a2a.yml
- group: build
  href: https://artifacts.apis.io/aspect/mcp/aspect-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aspect-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aspect/mcp/aspect-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aspect-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aspect/well-known/aspect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aspect-well-known.yml
- group: other
  href: https://artifacts.apis.io/aspect/hosts/aspect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aspect-hosts.yml
- group: build
  href: https://artifacts.apis.io/aspect/integrations/aspect-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aspect-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aspect/vendors/aspect-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aspect-vendors.yml
- group: build
  href: https://artifacts.apis.io/aspect/packages/aspect-packages.yml
  title: ''
  type: SDKs
  url: packages/aspect-packages.yml
- group: build
  href: https://artifacts.apis.io/aspect/packages/aspect-packages.yml
  title: ''
  type: Packages
  url: packages/aspect-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.aspect.inc/
- group: auth
  href: https://artifacts.apis.io/aspect/authentication/aspect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aspect-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aspect/security/aspect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aspect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aspect.inc
- group: docs
  title: ''
  type: Documentation
  url: https://aspect.inc/docs
- group: docs
  title: ''
  type: APIReference
  url: https://aspect.inc/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://aspect.inc/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://aspect.inc/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://aspect.inc/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://aspect.inc/pricing
- group: operate
  title: ''
  type: Support
  url: https://aspect.inc/contact
- group: start
  title: ''
  type: Login
  url: https://app.aspect.inc/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aspect.inc
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.aspect.inc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aspect-hq
- group: build
  title: ''
  type: CLI
  url: https://github.com/aspect-hq/aspect-cli
- group: operate
  title: ''
  type: SLA
  url: https://aspect.inc/legal/sla
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aspect.inc/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aspect.inc/legal/privacy-policy
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/NGca2AjGvM
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aspectinc
- group: other
  title: ''
  type: X
  url: https://x.com/aspectinc_
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Aspect-Inc
created: '2026-12-09'
description: 'Aspect (Aspect Ratio, Inc.) is the AI studio for creative teams: a shared canvas that brings a team''s media library, leading generative models and AI agents together so teams can create and edit images, video and audio collaboratively. Founded in 2025, based in New York City and backed by Y Combinator (Fall 2025), Aspect ships web, desktop, mobile and command-line clients, and documents a REST API at api.aspect.inc for authentication, media assets, shares and search.'
image: https://aspect.inc/_next/static/immutable/media/social-card.2g9q5qbntw-4a.png
json_schemas:
- name: AssetResponse
  property_count: 21
  slug: aspect-asset-response
- name: CommentCreateRequest
  property_count: 12
  slug: aspect-comment-create-request
- name: CommentResponse
  property_count: 20
  slug: aspect-comment-response
- name: DirectoryCreateResponse
  property_count: 11
  slug: aspect-directory-create-response
- name: DirectoryDetailsResponse
  property_count: 14
  slug: aspect-directory-details-response
- name: MetadataAttributeResponse
  property_count: 13
  slug: aspect-metadata-attribute-response
jsonld:
- class_count: 120
  name: Aspect Context
  property_count: 182
  slug: aspect-context
layout: provider
mcp_servers:
- description: Aspect's remote MCP server, documented in the Aspect docs, for finding footage, reading transcripts and document text, organizing media, generating images/video/audio/text, building connected canvases
  name: Aspect MCP server
  slug: aspect-mcp-server
modified: '2026-12-09'
name: Aspect
nav: Providers
network: true
overview: 'Aspect publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including API Keys API, Assets API, Attachments API, and 14 more. Tagged areas include Company, Artificial Intelligence, Generative AI, Creative Tools, and Video.


  The Aspect catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aspect''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 43 more developer resources.'
plans:
- name: Aspect Plans Pricing
  plan_count: 5
  slug: aspect-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Aspect Rate Limits
  slug: aspect-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Aspect API Rules
  rule_count: 59
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 9
  slug: aspect-rules
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 17.9
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.62
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 75.6
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Aspect Authentication
  slug: aspect-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Aspect Domain Security
  slug: aspect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: aspect-cli
  slug: aspect-cli
slug: aspect
tags:
- Company
- Artificial Intelligence
- Generative AI
- Creative Tools
- Video
- Media
- Collaboration
- Y Combinator
website: https://aspect.inc
---
