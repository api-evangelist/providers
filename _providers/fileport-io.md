---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Fileport Agentic Access
  operation_count: 8
  slug: fileport-io-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.fileport.io/v1
  baseurl_source: declared
  description: The Account API from Fileport, for account.
  name: Fileport Account API
  slug: fileport-io-account-api
- baseURL: https://api.fileport.io/v1
  baseurl_source: declared
  description: The Uploads API from Fileport, for uploads.
  name: Fileport Uploads API
  slug: fileport-io-uploads-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/fileport-io/agentic-access/fileport-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fileport-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fileport-io/rate-limits/fileport-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fileport-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fileport-io/plans/fileport-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fileport-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fileport-io/rules/fileport-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fileport-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fileport-io/json-ld/fileport-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fileport-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fileport-io/vocabulary/fileport-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fileport-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fileport-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fileport-io/data-model/fileport-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fileport-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/fileport-io/cli/fileport-io-cli.yml
  title: ''
  type: CLI
  url: cli/fileport-io-cli.yml
- group: design
  href: https://artifacts.apis.io/fileport-io/conventions/fileport-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fileport-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fileport-io/conventions/fileport-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fileport-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fileport-io/lifecycle/fileport-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fileport-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fileport-io/errors/fileport-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fileport-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fileport-io/errors/fileport-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fileport-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fileport-io/conformance/fileport-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fileport-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fileport-io/llms/fileport-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fileport-io-llms.txt
- group: build
  href: https://artifacts.apis.io/fileport-io/mcp/fileport-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fileport-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fileport-io/mcp/fileport-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fileport-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/fileport-io/hosts/fileport-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fileport-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fileport-io/integrations/fileport-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fileport-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fileport-io/vendors/fileport-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fileport-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fileport-io/packages/fileport-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fileport-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fileport-io/packages/fileport-io-packages.yml
  title: ''
  type: Packages
  url: packages/fileport-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/fileport-io/authentication/fileport-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fileport-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fileport-io/security/fileport-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fileport-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fileport.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fileport.io/api
- group: docs
  title: ''
  type: APIReference
  url: https://fileport.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://fileport.io/help/getting-started
- group: operate
  title: ''
  type: Support
  url: https://fileport.io/help
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fileport
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/fileport/cli
- group: commercial
  title: ''
  type: Pricing
  url: https://fileport.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://fileport.io/signup
- group: start
  title: ''
  type: Login
  url: https://fileport.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fileport.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fileport.io/privacy
- group: build
  title: ''
  type: Integrations
  url: https://fileport.io/integrations
- group: other
  title: ''
  type: DataResidency
  url: https://fileport.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fileport.io/privacy
created: '2026-12-25'
description: 'Fileport (Fileport Inc.) is a large-file transfer service: files are sent with a link that works as soon as the upload starts, so recipients can download before it finishes, with up to 20 GB free and no account. Beyond Send it offers file requests, Photobook albums, realtime shared folders (Collab), pastes and editable QR codes, plus apps for Microsoft Teams, Outlook, Google Workspace and Slack. Paid plans include the Fileport API, a bearer-key REST API for starting uploads, sending files in 100 MB parts, and listing, editing and deleting uploads, together with an open-source CLI that also runs as a local MCP server for AI assistants.'
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: Account
  property_count: 4
  slug: fileport-io-account
- name: FileParam
  property_count: 3
  slug: fileport-io-file-param
- name: StartedUpload
  property_count: 6
  slug: fileport-io-started-upload
- name: UploadEdit
  property_count: 8
  slug: fileport-io-upload-edit
- name: Upload
  property_count: 20
  slug: fileport-io-upload
- name: UploadStart
  property_count: 4
  slug: fileport-io-upload-start
jsonld:
- class_count: 13
  name: Fileport Io Context
  property_count: 39
  slug: fileport-io-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 8 tools listed.
  name: Fileport MCP server
  slug: fileport-mcp-server
modified: '2026-12-25'
name: Fileport
nav: Providers
network: true
overview: 'Fileport publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Account API and Uploads API. Tagged areas include Company, File Transfer, File Sharing, Large Files, and Uploads.


  The Fileport catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fileport''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, pricing, and 33 more developer resources.'
plans:
- name: Fileport Plans Pricing
  plan_count: 4
  slug: fileport-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 6
  name: Fileport Rate Limits
  slug: fileport-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Fileport API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: fileport-io-rules
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.11
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 87.0
    developer_ergonomics: 62.2
    discoverability: 71.7
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fileport Authentication
  slug: fileport-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fileport Domain Security
  slug: fileport-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: add-files-to-upload
  slug: fileport-io-add-files-to-upload
  url: https://artifacts.apis.io/fileport-io/skills/fileport-io-add-files-to-upload.md
- name: manage-uploads
  slug: fileport-io-manage-uploads
  url: https://artifacts.apis.io/fileport-io/skills/fileport-io-manage-uploads.md
- name: send-large-files
  slug: fileport-io-send-large-files
  url: https://artifacts.apis.io/fileport-io/skills/fileport-io-send-large-files.md
slug: fileport-io
tags:
- Company
- File Transfer
- File Sharing
- Large Files
- Uploads
- Storage
- MCP
- CLI
website: https://fileport.io/
---
