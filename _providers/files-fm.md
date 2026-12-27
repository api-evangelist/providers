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
    dry_run_mode: false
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
  score: 54.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 2
  name: Files.fm Agentic Access
  operation_count: 150
  slug: files-fm-agentic-access
  summary_line: 150 operations · 67 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.files.fm
  baseurl_source: declared
  description: Internal endpoints used by the Files.fm mobile/desktop app.
  name: Files.fm App API
  slug: files-fm-app-api
- baseURL: https://api.files.fm
  baseurl_source: declared
  description: Login, session validation and account info.
  name: Files.fm Auth & Session API
  slug: files-fm-auth-session-api
- baseURL: https://api.files.fm
  baseurl_source: declared
  description: The Files.fm web calendar over REST, one endpoint per MCP calendar tool. Reads use GET, changes POST with a JSON body and idempotency_key.
  name: Files.fm Calendar API
  slug: files-fm-calendar-api
- baseURL: https://api.files.fm
  baseurl_source: declared
  description: Public DMS/DVS actions for reviewed registers. All actions use POST; reads require section read/write access and writes require applicable edit permission.
  name: Files.fm DMS API
  slug: files-fm-dms-api
- baseURL: https://api.files.fm
  baseurl_source: declared
  description: Listing and sharing files for electronic signing.
  name: Files.fm E Signature API
  slug: files-fm-e-signature-api
- baseURL: https://api.files.fm
  baseurl_source: declared
  description: End-to-end encryption key storage and retrieval. Mostly used by the web client.
  name: Files.fm Encryption (E2E) API
  slug: files-fm-encryption-e2e-api
- baseURL: https://api.files.fm
  baseurl_source: declared
  description: File upload, download, metadata, rename, move, delete and restore.
  name: Files.fm Files API
  slug: files-fm-files-api
- baseURL: https://api.files.fm
  baseurl_source: declared
  description: Folder creation, listing, metadata, rename, move, delete and restore.
  name: Files.fm Folders API
  slug: files-fm-folders-api
- baseURL: https://api.files.fm
  baseurl_source: declared
  description: Hosted Model Context Protocol JSON-RPC endpoint for AI clients.
  name: Files.fm MCP API
  slug: files-fm-mcp-api
- baseURL: https://api.files.fm
  baseurl_source: declared
  description: Deleted items and earlier file versions, one endpoint per MCP recycle bin tool. Reads use GET, restores POST with a JSON body and idempotency_key.
  name: Files.fm Recycle Bin API
  slug: files-fm-recycle-bin-api
- baseURL: https://api.files.fm
  baseurl_source: declared
  description: Full-text search across files and folders (session-authenticated web/ajax endpoint).
  name: Files.fm Search API
  slug: files-fm-search-api
- baseURL: https://api.files.fm
  baseurl_source: declared
  description: Sharing, thumbnails, ZIP download, embedding and path-access URLs.
  name: Files.fm Sharing & Previews API
  slug: files-fm-sharing-previews-api
artifact_total: 37
common:
- group: agent
  href: https://artifacts.apis.io/files-fm/agentic-access/files-fm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/files-fm-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/files-fm/rate-limits/files-fm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/files-fm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/files-fm/plans/files-fm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/files-fm-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/files-fm/rules/files-fm-rules.yml
  title: ''
  type: Spectral
  url: rules/files-fm-rules.yml
- group: design
  href: https://artifacts.apis.io/files-fm/json-ld/files-fm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/files-fm-context.jsonld
- group: design
  href: https://artifacts.apis.io/files-fm/vocabulary/files-fm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/files-fm-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/files-fm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/files-fm/data-model/files-fm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/files-fm-data-model.yml
- group: design
  href: https://artifacts.apis.io/files-fm/components/files-fm-components.yml
  title: ''
  type: Components
  url: components/files-fm-components.yml
- group: design
  href: https://artifacts.apis.io/files-fm/conventions/files-fm-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/files-fm-conventions.yml
- group: design
  href: https://artifacts.apis.io/files-fm/conventions/files-fm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/files-fm-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://files.fm/nis2-compliance
- group: auth
  href: https://artifacts.apis.io/files-fm/authentication/files-fm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/files-fm-authentication.yml
- group: auth
  href: https://artifacts.apis.io/files-fm/scopes/files-fm-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/files-fm-scopes.yml
- group: design
  href: https://artifacts.apis.io/files-fm/lifecycle/files-fm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/files-fm-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/files-fm/errors/files-fm-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/files-fm-error-codes.yml
- group: design
  href: https://artifacts.apis.io/files-fm/errors/files-fm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/files-fm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/files-fm/conformance/files-fm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/files-fm-conformance.yml
- group: other
  href: https://artifacts.apis.io/files-fm/overlays/files-fm-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/files-fm-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/files-fm/llms/files-fm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/files-fm-llms.txt
- group: build
  href: https://artifacts.apis.io/files-fm/mcp/files-fm-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/files-fm-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/files-fm/mcp/files-fm-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/files-fm-mcp.yml
- group: auth
  href: https://artifacts.apis.io/files-fm/well-known/files-fm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/files-fm-security.txt
- group: auth
  href: https://artifacts.apis.io/files-fm/well-known/files-fm-chat-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/files-fm-chat-security.txt
- group: auth
  href: https://artifacts.apis.io/files-fm/well-known/files-fm-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/files-fm-api-security.txt
- group: agent
  href: https://artifacts.apis.io/files-fm/well-known/files-fm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/files-fm-well-known.yml
- group: other
  href: https://artifacts.apis.io/files-fm/hosts/files-fm-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/files-fm-hosts.yml
- group: build
  href: https://artifacts.apis.io/files-fm/integrations/files-fm-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/files-fm-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/files-fm/vendors/files-fm-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/files-fm-vendors.yml
- group: build
  href: https://artifacts.apis.io/files-fm/packages/files-fm-packages.yml
  title: ''
  type: SDKs
  url: packages/files-fm-packages.yml
- group: build
  href: https://artifacts.apis.io/files-fm/packages/files-fm-packages.yml
  title: ''
  type: Packages
  url: packages/files-fm-packages.yml
- group: company
  title: ''
  type: Website
  url: https://files.fm/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://files.fm/api.php
- group: docs
  title: ''
  type: Documentation
  url: https://files.fm/api/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.files.fm/api/docs/swagger/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.files.fm/api/docs/filesfm_api_storage.html
- group: agent
  title: ''
  type: LLMsTxt
  url: https://files.fm/llms.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://status.files.fm/
- group: operate
  title: ''
  type: Support
  url: https://files.fm/contact
- group: operate
  title: ''
  type: Forum
  url: https://forum.files.fm/
- group: operate
  title: ''
  type: FAQ
  url: https://files.fm/questions-about-online-file-storage
- group: company
  title: ''
  type: About
  url: https://files.fm/about
- group: company
  title: ''
  type: Blog
  url: https://files.fm/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://files.fm/storage-plans
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/filesfm
- group: commercial
  title: ''
  type: TermsOfService
  url: https://files.fm/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://files.fm/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://lv.linkedin.com/company/files.fm
- group: other
  title: ''
  type: X
  url: https://twitter.com/files_fm
- group: auth
  href: https://artifacts.apis.io/files-fm/security/files-fm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/files-fm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/files-fm/security/files-fm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/files-fm-domain-security.yml
created: '2026-12-24'
description: Files.fm is a cloud file storage, sharing and publishing platform operated by SIA "Files.fm" in Riga, Latvia, and run since 2007. It offers EU-hosted storage for files, photos and videos, desktop sync clients, and document management (DMS/DVS) registers. Developers can use a REST API (V2, plus a legacy V1) described in OpenAPI 3.0, a DMS/DVS API, an MCP connector for AI assistants, and WebDAV, FTP/FTPS, CalDAV and CardDAV protocol access.
image: https://files.fm/images/meta_share/files.fm-secure-cloud-storage.png
json_schemas:
- name: DvsClientValues
  property_count: 27
  slug: files-fm-dvs-client-values
- name: DvsField
  property_count: 15
  slug: files-fm-dvs-field
- name: FileInfo
  property_count: 21
  slug: files-fm-file-info
- name: FolderContentItem
  property_count: 19
  slug: files-fm-folder-content-item
- name: FolderInfo
  property_count: 22
  slug: files-fm-folder-info
- name: RecentFeedback
  property_count: 8
  slug: files-fm-recent-feedback
jsonld:
- class_count: 54
  name: Files Fm Context
  property_count: 227
  slug: files-fm-context
layout: provider
mcp_servers:
- description: Remote MCP server at files.fm requiring OAuth; 74 tools listed.
  name: Files.fm Hosted MCP Server
  slug: filesfm-hosted-mcp
modified: '2026-12-24'
name: Files.fm
nav: Providers
network: true
overview: 'Files.fm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including App API, Auth & Session API, Calendar API, and 9 more. Tagged areas include Cloud Storage, File Sharing, Document Management, WebDAV, and MCP.


  The Files.fm catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Files.fm''s developer surface includes authentication, documentation, API reference, getting-started guide, support, FAQ, engineering blog, and 44 more developer resources.'
plans:
- name: Files.fm Plans Pricing
  plan_count: 5
  slug: files-fm-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 9
  name: Files.fm Rate Limits
  slug: files-fm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Files.fm API Rules
  rule_count: 61
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 11
  slug: files-fm-rules
scopes:
- name: Files.fm Scopes
  scope_count: 10
  slug: files-fm-scopes
  summary_line: 10 scopes
score:
  band: strong
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.05
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 73.4
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 57.1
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
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Files.fm Authentication
  slug: files-fm-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: Files.fm Domain Security
  slug: files-fm-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Files.fm Vulnerability Disclosure
  slug: files-fm-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 9
skills:
- name: browse-and-read-files
  slug: files-fm-browse-and-read-files
  url: https://artifacts.apis.io/files-fm/skills/files-fm-browse-and-read-files.md
- name: dvs-task-workflow
  slug: files-fm-dvs-task-workflow
  url: https://artifacts.apis.io/files-fm/skills/files-fm-dvs-task-workflow.md
- name: manage-calendar-events
  slug: files-fm-manage-calendar-events
  url: https://artifacts.apis.io/files-fm/skills/files-fm-manage-calendar-events.md
- name: files-fm-manage-folder
  slug: files-fm-manage-folder
  url: https://artifacts.apis.io/files-fm/skills/files-fm-manage-folder.md
- name: recover-deleted-or-previous-versions
  slug: files-fm-recover-deleted-or-previous-versions
  url: https://artifacts.apis.io/files-fm/skills/files-fm-recover-deleted-or-previous-versions.md
- name: files-fm-recycle-bin-restore
  slug: files-fm-recycle-bin-restore
  url: https://artifacts.apis.io/files-fm/skills/files-fm-recycle-bin-restore.md
- name: files-fm-send-email
  slug: files-fm-send-email
  url: https://artifacts.apis.io/files-fm/skills/files-fm-send-email.md
- name: upload-and-organize
  slug: files-fm-upload-and-organize
  url: https://artifacts.apis.io/files-fm/skills/files-fm-upload-and-organize.md
- name: files-fm-upload-and-retrieve
  slug: files-fm-upload-and-retrieve
  url: https://artifacts.apis.io/files-fm/skills/files-fm-upload-and-retrieve.md
slug: files-fm
tags:
- Cloud Storage
- File Sharing
- Document Management
- WebDAV
- MCP
- Latvia
- Company
website: https://files.fm/
---
