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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: QRdx Agentic Access
  operation_count: 32
  slug: qrdx-dev-agentic-access
  summary_line: 32 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.qrdx.dev/v1
  baseurl_source: declared
  description: QR codes painted into AI artwork, checked to scan, on the workspace's monthly AI art allowance.
  name: QRdx AI art API
  slug: qrdx-dev-ai-art-api
- baseURL: https://api.qrdx.dev/v1
  baseurl_source: declared
  description: 'Static barcodes (EAN, UPC, Code 128, Data Matrix and more): keyless images, and barcodes saved to a workspace.'
  name: QRdx Barcodes API
  slug: qrdx-dev-barcodes-api
- baseURL: https://api.qrdx.dev/v1
  baseurl_source: declared
  description: 'Dynamic QR codes: a short link you can point anywhere after printing.'
  name: QRdx Codes API
  slug: qrdx-dev-codes-api
- baseURL: https://api.qrdx.dev/v1
  baseurl_source: declared
  description: Published community frames and themes, read-only and keyless.
  name: QRdx Community API
  slug: qrdx-dev-community-api
- baseURL: https://api.qrdx.dev/v1
  baseurl_source: declared
  description: 'Sales and sign-ups attributed to the scan behind them. Under the QRdx commercial license: on a self-hosted server only where a valid license key from QRdx turns conversion tracking on.'
  name: QRdx Conversions API
  slug: qrdx-dev-conversions-api
- baseURL: https://api.qrdx.dev/v1
  baseurl_source: declared
  description: REST Hooks subscriptions for Zapier, Make and n8n.
  name: QRdx Hooks API
  slug: qrdx-dev-hooks-api
- baseURL: https://api.qrdx.dev/v1
  baseurl_source: declared
  description: Old paths on a code's custom domain that also open it, so codes printed with another provider's links keep working.
  name: QRdx Path aliases API
  slug: qrdx-dev-path-aliases-api
- baseURL: https://api.qrdx.dev/v1
  baseurl_source: declared
  description: The user behind the key or token.
  name: QRdx Profile API
  slug: qrdx-dev-profile-api
- baseURL: https://api.qrdx.dev/v1
  baseurl_source: declared
  description: Keyless QR code images for `<img>` tags, emails and scripts.
  name: QRdx QR images API
  slug: qrdx-dev-qr-images-api
- baseURL: https://api.qrdx.dev/v1
  baseurl_source: declared
  description: Scan analytics of a code.
  name: QRdx Scans API
  slug: qrdx-dev-scans-api
- baseURL: https://api.qrdx.dev/v1
  baseurl_source: declared
  description: The user's saved QR designs.
  name: QRdx Themes API
  slug: qrdx-dev-themes-api
artifact_total: 34
asyncapis:
- description: ''
  name: Qrdx Dev Webhooks
  slug: qrdx-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/qrdx-dev/agentic-access/qrdx-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qrdx-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/qrdx-dev/rate-limits/qrdx-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qrdx-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qrdx-dev/plans/qrdx-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qrdx-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/qrdx-dev/rules/qrdx-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/qrdx-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/qrdx-dev/json-ld/qrdx-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qrdx-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/qrdx-dev/vocabulary/qrdx-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qrdx-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/qrdx-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/qrdx-dev/asyncapi/qrdx-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/qrdx-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/qrdx-dev/data-model/qrdx-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qrdx-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/qrdx-dev/components/qrdx-dev-components.yml
  title: ''
  type: Components
  url: components/qrdx-dev-components.yml
- group: build
  href: https://artifacts.apis.io/qrdx-dev/cli/qrdx-dev-cli.yml
  title: ''
  type: CLI
  url: cli/qrdx-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/qrdx-dev/changelog/qrdx-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qrdx-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/qrdx-dev/conventions/qrdx-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/qrdx-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/qrdx-dev/conventions/qrdx-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qrdx-dev-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://qrdx.dev/security
- group: auth
  href: https://artifacts.apis.io/qrdx-dev/authentication/qrdx-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qrdx-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/qrdx-dev/lifecycle/qrdx-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qrdx-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/qrdx-dev/errors/qrdx-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qrdx-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qrdx-dev/conformance/qrdx-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qrdx-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/qrdx-dev/overlays/qrdx-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/qrdx-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/qrdx-dev/llms/qrdx-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qrdx-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/qrdx-dev/mcp/qrdx-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/qrdx-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/qrdx-dev/mcp/qrdx-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qrdx-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/qrdx-dev/well-known/qrdx-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qrdx-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/qrdx-dev/well-known/qrdx-dev-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qrdx-dev-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/qrdx-dev/well-known/qrdx-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qrdx-dev-api-security.txt
- group: agent
  href: https://artifacts.apis.io/qrdx-dev/well-known/qrdx-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qrdx-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/qrdx-dev/hosts/qrdx-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qrdx-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/qrdx-dev/integrations/qrdx-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/qrdx-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/qrdx-dev/vendors/qrdx-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/qrdx-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/qrdx-dev/packages/qrdx-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/qrdx-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/qrdx-dev/packages/qrdx-dev-packages.yml
  title: ''
  type: Packages
  url: packages/qrdx-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/qrdx-dev/scopes/qrdx-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/qrdx-dev-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://qrdx.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://qrdx.dev/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://qrdx.dev/docs/developers
- group: docs
  title: ''
  type: APIReference
  url: https://qrdx.dev/docs/developers/rest-api
- group: docs
  title: ''
  type: APIReference
  url: https://qrdx.dev/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://qrdx.dev/docs/developers/quickstart
- group: operate
  title: ''
  type: HelpCenter
  url: https://qrdx.dev/docs/help
- group: operate
  title: ''
  type: Support
  url: https://qrdx.dev/docs/help/contact
- group: company
  title: ''
  type: Blog
  url: https://qrdx.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://qrdx.dev/changelogs
- group: operate
  title: ''
  type: Roadmap
  url: https://qrdx.dev/docs/help/whats-new
- group: commercial
  title: ''
  type: Pricing
  url: https://qrdx.dev/pricing
- group: start
  title: ''
  type: Sandbox
  url: https://qrdx.dev/playground
- group: auth
  title: ''
  type: Security
  url: https://qrdx.dev/security
- group: company
  title: ''
  type: Newsroom
  url: https://qrdx.dev/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qrdxinc
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/qrdxinc/qrdx
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qrdx/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/856fWMrYBm
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qrdx.dev/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qrdx.dev/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/qrdx-dev/security/qrdx-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qrdx-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qrdx-dev/security/qrdx-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qrdx-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/qrdx-dev/security/qrdx-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qrdx-dev-domain-security.yml
created: '2026-12-24'
description: QRdx is an open-source QR code platform (AGPL, self-hostable) offering free static QR codes with no sign-up or watermark, and dynamic QR codes with hosted pages and scan analytics that keep working regardless of plan. Codes can be designed with logos, colors and frames. For developers QRdx publishes a REST API with OAuth, a no-key image API that returns SVG and PNG, webhooks, an MCP server for AI assistants such as Claude, ChatGPT and Cursor, a CLI and a React component library.
image: https://qrdx.dev/opengraph-image
json_schemas:
- name: CodeInput
  property_count: 7
  slug: qrdx-dev-code-input
- name: Code
  property_count: 23
  slug: qrdx-dev-code
- name: CodeUpdate
  property_count: 12
  slug: qrdx-dev-code-update
- name: CommunityItemDetail
  property_count: 19
  slug: qrdx-dev-community-item-detail
- name: HealthReport
  property_count: 6
  slug: qrdx-dev-health-report
- name: ScanAnalytics
  property_count: 19
  slug: qrdx-dev-scan-analytics
jsonld:
- class_count: 31
  name: Qrdx Dev Context
  property_count: 162
  slug: qrdx-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.qrdx.dev requiring OAuth; 24 tools listed.
  name: QRdx MCP Server
  slug: qrdx-mcp-server
modified: '2026-12-24'
name: QRdx
nav: Providers
network: true
overview: 'QRdx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including AI art API, Barcodes API, Codes API, and 8 more. Tagged areas include Company, QR Codes, Dynamic QR Codes, Barcodes, and Analytics.


  The QRdx catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  QRdx''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 50 more developer resources.'
plans:
- name: QRdx Plans Pricing
  plan_count: 4
  slug: qrdx-dev-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 8
  name: QRdx Rate Limits
  slug: qrdx-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 119
  extends:
  - spectral:oas
  name: QRdx API Rules
  rule_count: 78
  severity_counts:
    error: 64
    hint: 0
    info: 3
    warn: 11
  slug: qrdx-dev-rules
scopes:
- name: QRdx Scopes
  scope_count: 4
  slug: qrdx-dev-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: exemplar
  composite: 76.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.21
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 86.5
    developer_ergonomics: 80.8
    discoverability: 86.7
    operational_transparency: 69.0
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
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: QRdx Authentication
  slug: qrdx-dev-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: QRdx Domain Security
  slug: qrdx-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: QRdx Vulnerability Disclosure
  slug: qrdx-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: QRdx Trust Center
  slug: qrdx-dev-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 5
skills:
- name: qrdx-dev-ai-qr-art
  slug: qrdx-dev-ai-qr-art
  url: https://artifacts.apis.io/qrdx-dev/skills/qrdx-dev-ai-qr-art.md
- name: qrdx-dev-barcodes
  slug: qrdx-dev-barcodes
  url: https://artifacts.apis.io/qrdx-dev/skills/qrdx-dev-barcodes.md
- name: qrdx-dev-conversions
  slug: qrdx-dev-conversions
  url: https://artifacts.apis.io/qrdx-dev/skills/qrdx-dev-conversions.md
- name: qrdx-dev-dynamic-qr
  slug: qrdx-dev-dynamic-qr
  url: https://artifacts.apis.io/qrdx-dev/skills/qrdx-dev-dynamic-qr.md
- name: qrdx-dev-webhooks
  slug: qrdx-dev-webhooks
  url: https://artifacts.apis.io/qrdx-dev/skills/qrdx-dev-webhooks.md
slug: qrdx-dev
tags:
- Company
- QR Codes
- Dynamic QR Codes
- Barcodes
- Analytics
- Open Source
- MCP
- REST API
website: https://qrdx.dev/
---
