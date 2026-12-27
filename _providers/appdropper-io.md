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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://appdropper.io/api/v1
  baseurl_source: declared
  description: The App Dropper REST API is the automation surface every App Dropper client (CLI, GitHub Action, Fastlane plugin, MCP server) is built on. A bearer API token with the single upload:builds scope reserv
  name: App Dropper REST API
  slug: app-dropper-rest-api
- description: '@appdropper/mcp is App Dropper''s local stdio Model Context Protocol server. It lets Claude Code, Cursor, VS Code Copilot and other MCP clients find local .apk and .ipa files, upload a build and return'
  name: App Dropper MCP Server
  slug: app-dropper-mcp-server
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/appdropper-io/rate-limits/appdropper-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appdropper-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/appdropper-io/plans/appdropper-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appdropper-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/appdropper-io/rules/appdropper-io-rules.yml
  title: ''
  type: Spectral
  url: rules/appdropper-io-rules.yml
- group: design
  href: https://artifacts.apis.io/appdropper-io/json-ld/appdropper-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/appdropper-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/appdropper-io/vocabulary/appdropper-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/appdropper-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/appdropper-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/appdropper-io/data-model/appdropper-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appdropper-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/appdropper-io/cli/appdropper-io-cli.yml
  title: ''
  type: CLI
  url: cli/appdropper-io-cli.yml
- group: design
  href: https://artifacts.apis.io/appdropper-io/conventions/appdropper-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appdropper-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/appdropper-io/security/appdropper-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/appdropper-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/appdropper-io/authentication/appdropper-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appdropper-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/appdropper-io/lifecycle/appdropper-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appdropper-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/appdropper-io/errors/appdropper-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appdropper-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appdropper-io/conformance/appdropper-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appdropper-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/appdropper-io/overlays/appdropper-io-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appdropper-io-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/appdropper-io/llms/appdropper-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appdropper-io-llms.txt
- group: build
  href: https://artifacts.apis.io/appdropper-io/mcp/appdropper-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/appdropper-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/appdropper-io/mcp/appdropper-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/appdropper-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/appdropper-io/well-known/appdropper-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/appdropper-io-security.txt
- group: agent
  href: https://artifacts.apis.io/appdropper-io/well-known/appdropper-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appdropper-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/appdropper-io/hosts/appdropper-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/appdropper-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/appdropper-io/integrations/appdropper-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/appdropper-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/appdropper-io/vendors/appdropper-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/appdropper-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/appdropper-io/packages/appdropper-io-packages.yml
  title: ''
  type: SDKs
  url: packages/appdropper-io-packages.yml
- group: build
  href: https://artifacts.apis.io/appdropper-io/packages/appdropper-io-packages.yml
  title: ''
  type: Packages
  url: packages/appdropper-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://appdropper.io/status
- group: auth
  href: https://artifacts.apis.io/appdropper-io/security/appdropper-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/appdropper-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/appdropper-io/security/appdropper-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appdropper-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appdropper.io/
- group: docs
  title: ''
  type: Documentation
  url: https://appdropper.io/help
- group: docs
  title: ''
  type: APIReference
  url: https://appdropper.io/help/api
- group: start
  title: ''
  type: GettingStarted
  url: https://appdropper.io/help/uploading-your-first-build
- group: operate
  title: ''
  type: Support
  url: https://appdropper.io/help
- group: operate
  title: ''
  type: Contact
  url: https://appdropper.io/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://appdropper.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appdropper.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appdropper.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appdropper-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/appdropper/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AppDropper
- group: other
  title: ''
  type: X
  url: https://x.com/appdropper
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://appdropper.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://appdropper.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://appdropper.io/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://appdropper.io/report
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://appdropper.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: App Dropper is a beta app distribution platform from Flixsol Ltd (United Kingdom) for sharing Android (.apk) and iOS (.ipa) test builds. Developers upload a build and get a permanent install link and QR code that testers open on their phone; uploads are grouped by bundle ID, invited testers are notified by email and push, and feedback comes back to the same place. Builds can be uploaded from the dashboard, the appdropper CLI on npm, a GitHub Action, Codemagic, Bitrise, CircleCI, a Fastlane plugin, a token-authenticated REST API, or a local stdio MCP server for AI coding agents.
image: https://appdropper.io/icon-192.png
json_schemas:
- name: GetV1MeResponse
  property_count: 1
  slug: appdropper-io-get-v1-me-response
- name: PostV1UploadsRequest
  property_count: 5
  slug: appdropper-io-post-v1-uploads-request
- name: PostV1UploadsResponse
  property_count: 6
  slug: appdropper-io-post-v1-uploads-response
jsonld:
- class_count: 3
  name: Appdropper Io Context
  property_count: 12
  slug: appdropper-io-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 6 tools listed.
  name: App Dropper MCP Server
  slug: app-dropper-mcp-server
modified: '2026-12-24'
name: App Dropper
nav: Providers
network: true
overview: 'App Dropper is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Mobile App Distribution, Beta Testing, CI/CD, and Developer Tools.


  The App Dropper catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  App Dropper''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, pricing, and 38 more developer resources.'
plans:
- name: App Dropper Plans Pricing
  plan_count: 4
  slug: appdropper-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: App Dropper Rate Limits
  slug: appdropper-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: App Dropper API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: appdropper-io-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.59
      facet: regulatory
      mean: 15.1
      score: 45.7
      weight: 0.15
    base: 47.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.01
  coverage:
    artifact_dirs: 26
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 62.2
    discoverability: 81.7
    operational_transparency: 57.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: App Dropper Authentication
  slug: appdropper-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: App Dropper Domain Security
  slug: appdropper-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: App Dropper Vulnerability Disclosure
  slug: appdropper-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: upload-build-and-share
  slug: appdropper-io-upload-build-and-share
  url: https://artifacts.apis.io/appdropper-io/skills/appdropper-io-upload-build-and-share.md
slug: appdropper-io
tags:
- Company
- Mobile App Distribution
- Beta Testing
- CI/CD
- Developer Tools
- MCP
- Android
- iOS
website: https://appdropper.io/
---
