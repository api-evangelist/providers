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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted remote MCP server (streamable HTTP, OAuth) that lets AI agents discover ConvertAPI converters, read the parameters a conversion accepts, and run file conversions as structured tool calls; also '
  name: ConvertAPI MCP Server
  slug: convertapi-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/convertapi-io/rate-limits/convertapi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/convertapi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/convertapi-io/plans/convertapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/convertapi-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/convertapi-io/changelog/convertapi-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/convertapi-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/convertapi-io/conventions/convertapi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/convertapi-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/convertapi-io/sandbox/convertapi-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/convertapi-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.convertapi.com/
- group: auth
  href: https://artifacts.apis.io/convertapi-io/authentication/convertapi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convertapi-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/convertapi-io/scopes/convertapi-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/convertapi-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/convertapi-io/lifecycle/convertapi-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/convertapi-io-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.convertapi.com/
- group: design
  href: https://artifacts.apis.io/convertapi-io/lifecycle/convertapi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/convertapi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/convertapi-io/errors/convertapi-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/convertapi-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/convertapi-io/llms/convertapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convertapi-io-llms.txt
- group: build
  href: https://artifacts.apis.io/convertapi-io/mcp/convertapi-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/convertapi-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/convertapi-io/mcp/convertapi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/convertapi-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/convertapi-io/well-known/convertapi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/convertapi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/convertapi-io/hosts/convertapi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/convertapi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/convertapi-io/integrations/convertapi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/convertapi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/convertapi-io/vendors/convertapi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/convertapi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/convertapi-io/packages/convertapi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/convertapi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/convertapi-io/packages/convertapi-io-packages.yml
  title: ''
  type: Packages
  url: packages/convertapi-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/convertapi-io/security/convertapi-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/convertapi-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/convertapi-io/security/convertapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convertapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.convertapi.com/integrations/mcp-server
- group: docs
  title: ''
  type: Documentation
  url: https://www.convertapi.com/docs/mcp-server
- group: start
  title: ''
  type: GettingStarted
  url: https://www.convertapi.com/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ConvertAPI
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ConvertAPI/convertapi-mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.convertapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.convertapi.com/a/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.convertapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.convertapi.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.convertapi.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.convertapi.com/support
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.convertapi.com/changelog
- group: other
  title: ''
  type: Subprocessors
  url: https://www.convertapi.com/compliance
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.convertapi.com/compliance
- group: other
  title: ''
  type: DataResidency
  url: https://www.convertapi.com/docs/servers-location
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.convertapi.com/privacy-policy
created: '2026-12-24'
description: ConvertAPI MCP Server is ConvertAPI's Model Context Protocol server, which exposes the ConvertAPI file conversion and document processing platform (Office, PDF, image, email, eBook and CAD formats; merge, compress, OCR, watermark and redact PDFs) as discoverable tools for AI agents and MCP-compatible clients such as Claude Desktop and Cline. ConvertAPI hosts a remote streamable-HTTP endpoint at https://mcp.convertapi.io that authenticates with OAuth (its protected-resource metadata names www.convertapi.com as the authorization server), and publishes an MIT-licensed .NET reference server on GitHub (ConvertAPI/convertapi-mcp) for self-hosting with a ConvertAPI API token. Tool parameters are validated against ConvertAPI's live OpenAPI definition at v2.convertapi.com. The company itself, ConvertAPI (convertapi.com), is profiled separately in the catalog as convertapi.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/convertapi.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.convertapi.io over streamable HTTP requiring OAuth; 4 tools listed.
  name: ConvertAPI MCP Server MCP Server
  slug: com-convertapi-mcp
modified: '2026-12-24'
name: ConvertAPI MCP Server
nav: Providers
network: true
overview: 'ConvertAPI MCP Server is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include MCP, AI Agents, File Conversion, PDF, and Documents.


  ConvertAPI MCP Server''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, pricing, signup flow, and 32 more developer resources.'
plans:
- name: ConvertAPI MCP Server Plans Pricing
  plan_count: 5
  slug: convertapi-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: ConvertAPI MCP Server Rate Limits
  slug: convertapi-io-rate-limits
scopes:
- name: ConvertAPI MCP Server Scopes
  scope_count: 1
  slug: convertapi-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    base: 42.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.39
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 69.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ConvertAPI MCP Server Authentication
  slug: convertapi-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ConvertAPI MCP Server Domain Security
  slug: convertapi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ConvertAPI MCP Server Trust Center
  slug: convertapi-io-trust-center
  summary_line: ISO 27001, SOC 2, HIPAA, GDPR
slug: convertapi-io
tags:
- MCP
- AI Agents
- File Conversion
- PDF
- Documents
- OCR
website: https://www.convertapi.com/integrations/mcp-server
---
