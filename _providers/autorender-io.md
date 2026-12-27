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
  - sandbox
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Autorender Agentic Access
  operation_count: 17
  slug: autorender-io-agentic-access
  summary_line: 17 operations · 12 acting
api_count: 1
apis:
- description: Hosted remote MCP server (Streamable HTTP) that lets AI clients upload, list, rename, tag and delete assets and manage folders in an Autorender workspace, authorized via OAuth 2.0 with PKCE or a Beare
  name: Autorender MCP Server
  slug: autorender-mcp-server
- baseURL: https://app-api.autorender.io
  baseurl_source: declared
  description: File management endpoints (API key required)
  name: Autorender Files API
  slug: autorender-io-files-api
- baseURL: https://app-api.autorender.io
  baseurl_source: declared
  description: Folder management endpoints (API key required)
  name: Autorender Folders API
  slug: autorender-io-folders-api
- baseURL: https://app-api.autorender.io
  baseurl_source: declared
  description: Source management endpoints (API key required)
  name: Autorender Sources API
  slug: autorender-io-sources-api
- baseURL: https://app-api.autorender.io
  baseurl_source: declared
  description: Upload endpoints (API key required)
  name: Autorender Uploads API
  slug: autorender-io-uploads-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/autorender-io/agentic-access/autorender-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autorender-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/autorender-io/rate-limits/autorender-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autorender-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autorender-io/plans/autorender-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autorender-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autorender-io/rules/autorender-io-rules.yml
  title: ''
  type: Spectral
  url: rules/autorender-io-rules.yml
- group: design
  href: https://artifacts.apis.io/autorender-io/vocabulary/autorender-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autorender-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/autorender-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/autorender-io/changelog/autorender-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/autorender-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/autorender-io/conventions/autorender-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autorender-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/autorender-io/sandbox/autorender-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/autorender-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/autorender-io/scopes/autorender-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autorender-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/autorender-io/errors/autorender-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autorender-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autorender-io/conformance/autorender-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autorender-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autorender-io/llms/autorender-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autorender-io-llms.txt
- group: build
  href: https://artifacts.apis.io/autorender-io/mcp/autorender-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/autorender-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/autorender-io/mcp/autorender-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autorender-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/autorender-io/well-known/autorender-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autorender-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/autorender-io/hosts/autorender-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/autorender-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/autorender-io/integrations/autorender-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/autorender-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/autorender-io/vendors/autorender-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/autorender-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/autorender-io/packages/autorender-io-packages.yml
  title: ''
  type: SDKs
  url: packages/autorender-io-packages.yml
- group: build
  href: https://artifacts.apis.io/autorender-io/packages/autorender-io-packages.yml
  title: ''
  type: Packages
  url: packages/autorender-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/autorender-io/authentication/autorender-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autorender-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/autorender-io/security/autorender-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autorender-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autorender.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.autorender.io/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://www.autorender.io/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.autorender.io/docs/create-an-api-key
- group: company
  title: ''
  type: Blog
  url: https://www.autorender.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.autorender.io/changelog
- group: start
  title: ''
  type: Login
  url: https://app.autorender.io/login
- group: operate
  title: ''
  type: Support
  url: https://www.autorender.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autorender.io/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.autorender.io/legal/terms-of-service
- group: commercial
  title: ''
  type: Pricing
  url: https://www.autorender.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/autorender
- group: other
  title: ''
  type: Subprocessors
  url: https://www.autorender.io/legal/sub-processors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.autorender.io/legal/privacy-policy
created: '2026-12-24'
description: 'Autorender (Autorender Inc.) is a media infrastructure platform for dynamic image and video transformation delivered via CDN: developers resize, crop, apply effects, overlay layers and auto-optimize media through URL parameters, and upload and manage assets in a media library backed by their own S3, GCS or Azure storage. It publishes a REST upload and asset-management API with an OpenAPI contract, SDKs for JavaScript frameworks, Node.js, Python, Java, Ruby and .NET, and a hosted remote MCP server authorized with OAuth. Autorender now describes itself as First Media Cloud, part of First.new.'
image: https://assets.autorender.io/LOKVTtKVGb/upload-sdk.png
layout: provider
mcp_servers:
- description: Remote MCP server at api-mcp.autorender.io requiring OAuth; 13 tools listed.
  name: Autorender MCP Server
  slug: autorender-mcp-server
modified: '2026-12-24'
name: Autorender
nav: Providers
network: true
overview: 'Autorender publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Files API, Folders API, Sources API, and 2 more. Tagged areas include Company, Media, Image, Video, and CDN.


  The Autorender catalog on APIs.io includes 1 Spectral governance ruleset.


  Autorender''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 30 more developer resources.'
plans:
- name: Autorender Plans Pricing
  plan_count: 4
  slug: autorender-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Autorender Rate Limits
  slug: autorender-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Autorender API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 3
  slug: autorender-io-rules
scopes:
- name: Autorender Scopes
  scope_count: 1
  slug: autorender-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.05
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 59.5
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Autorender Authentication
  slug: autorender-io-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Autorender Domain Security
  slug: autorender-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: autorender-io-connect-storage-source
  slug: autorender-io-connect-storage-source
  url: https://artifacts.apis.io/autorender-io/skills/autorender-io-connect-storage-source.md
- name: autorender-io-manage-files
  slug: autorender-io-manage-files
  url: https://artifacts.apis.io/autorender-io/skills/autorender-io-manage-files.md
- name: autorender-io-upload-media
  slug: autorender-io-upload-media
  url: https://artifacts.apis.io/autorender-io/skills/autorender-io-upload-media.md
slug: autorender-io
tags:
- Company
- Media
- Image
- Video
- CDN
- Image Transformation
- Digital Asset Management
- MCP
website: https://autorender.io/
---
