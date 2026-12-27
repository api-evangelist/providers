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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: FileChanger Agentic Access
  operation_count: 30
  slug: filechanger-io-agentic-access
  summary_line: 30 operations · 18 acting
api_count: 2
apis:
- description: Hosted Model Context Protocol server speaking JSON-RPC over the Streamable HTTP transport, letting AI assistants convert text and files and drive the Verified Workflows API with the same scoped API ke
  name: FileChanger MCP Server
  slug: filechanger-mcp-server
- baseURL: https://filechanger.io
  baseurl_source: declared
  description: The Convert API from FileChanger, for convert.
  name: FileChanger Convert API
  slug: filechanger-io-convert-api
- baseURL: https://filechanger.io
  baseurl_source: declared
  description: The Formats API from FileChanger, for formats.
  name: FileChanger Formats API
  slug: filechanger-io-formats-api
- baseURL: https://filechanger.io
  baseurl_source: declared
  description: The Jobs API from FileChanger, for jobs.
  name: FileChanger Jobs API
  slug: filechanger-io-jobs-api
- baseURL: https://filechanger.io
  baseurl_source: declared
  description: The Workflows API from FileChanger, for workflows.
  name: FileChanger Workflows API
  slug: filechanger-io-workflows-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/filechanger-io/agentic-access/filechanger-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/filechanger-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/filechanger-io/rate-limits/filechanger-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/filechanger-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/filechanger-io/plans/filechanger-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filechanger-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filechanger-io/rules/filechanger-io-rules.yml
  title: ''
  type: Spectral
  url: rules/filechanger-io-rules.yml
- group: design
  href: https://artifacts.apis.io/filechanger-io/conventions/filechanger-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/filechanger-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/filechanger-io/conventions/filechanger-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filechanger-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/filechanger-io/lifecycle/filechanger-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/filechanger-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/filechanger-io/errors/filechanger-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/filechanger-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/filechanger-io/conformance/filechanger-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filechanger-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/filechanger-io/overlays/filechanger-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/filechanger-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/filechanger-io/llms/filechanger-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filechanger-io-llms.txt
- group: build
  href: https://artifacts.apis.io/filechanger-io/mcp/filechanger-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/filechanger-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/filechanger-io/mcp/filechanger-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/filechanger-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/filechanger-io/hosts/filechanger-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/filechanger-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/filechanger-io/integrations/filechanger-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/filechanger-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/filechanger-io/packages/filechanger-io-packages.yml
  title: ''
  type: SDKs
  url: packages/filechanger-io-packages.yml
- group: build
  href: https://artifacts.apis.io/filechanger-io/packages/filechanger-io-packages.yml
  title: ''
  type: Packages
  url: packages/filechanger-io-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://filechanger.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/filechanger-io/authentication/filechanger-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filechanger-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://filechanger.io/
- group: auth
  href: https://artifacts.apis.io/filechanger-io/security/filechanger-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/filechanger-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/filechanger-io/security/filechanger-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filechanger-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://filechanger.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://filechanger.io/pricing
- group: start
  title: ''
  type: Login
  url: https://filechanger.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filechanger.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filechanger.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://filechanger.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://filechanger.io/security
created: '2026-12-25'
description: FileChanger is an online file conversion service operated by LAMBDA TRAVELLER LTD (England and Wales) that converts documents, images, audio, video, spreadsheets, archives and fonts. Its REST API offers a blocking one-request conversion, an asynchronous jobs flow for large inputs up to 2 GiB, and Verified Conversion Workflows with preflight inspection, immutable versioned recipes, deterministic quality checks, release gating, regression suites and signed webhook delivery. The same API key also drives a hosted Model Context Protocol server at filechanger.io/mcp, an npm stdio proxy, and n8n, Zapier and Make integrations.
image: https://filechanger.io/static/img/social-card.png?h=5fgL5Eu1paqWWRFyU614xJ7kZVu0tEDd92RCwAgTNas
layout: provider
mcp_servers:
- description: Remote MCP server at filechanger.io over streamable HTTP requiring an API key; 13 tools listed.
  name: FileChanger MCP Server
  slug: filechanger-mcp
modified: '2026-12-25'
name: FileChanger
nav: Providers
network: true
overview: 'FileChanger publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Convert API, Formats API, Jobs API, and 2 more. Tagged areas include Company, File Conversion, Documents, Media Conversion, and MCP.


  The FileChanger catalog on APIs.io includes 1 Spectral governance ruleset.


  FileChanger''s developer surface includes API reference, authentication, documentation, pricing, and 25 more developer resources.'
plans:
- name: FileChanger Plans Pricing
  plan_count: 2
  slug: filechanger-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: FileChanger Rate Limits
  slug: filechanger-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: FileChanger API Rules
  rule_count: 35
  severity_counts:
    error: 29
    hint: 0
    info: 2
    warn: 4
  slug: filechanger-io-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 45.3
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FileChanger Authentication
  slug: filechanger-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: FileChanger Domain Security
  slug: filechanger-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FileChanger Trust Center
  slug: filechanger-io-trust-center
  summary_line: trust center published
slug: filechanger-io
tags:
- Company
- File Conversion
- Documents
- Media Conversion
- MCP
- Workflows
- Developer Tools
website: https://filechanger.io/
---
