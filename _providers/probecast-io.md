---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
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
  score: 41.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Probecast Agentic Access
  operation_count: 11
  slug: probecast-io-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.probecast.io/v1
  baseurl_source: declared
  description: The Catalog API from Probecast, for catalog.
  name: Probecast Catalog API
  slug: probecast-io-catalog-api
- baseURL: https://api.probecast.io/v1
  baseurl_source: declared
  description: The Clients API from Probecast, for clients.
  name: Probecast Clients API
  slug: probecast-io-clients-api
- baseURL: https://api.probecast.io/v1
  baseurl_source: declared
  description: The Heartbeats API from Probecast, for heartbeats.
  name: Probecast Heartbeats API
  slug: probecast-io-heartbeats-api
- baseURL: https://api.probecast.io/v1
  baseurl_source: declared
  description: The Incidents API from Probecast, for incidents.
  name: Probecast Incidents API
  slug: probecast-io-incidents-api
- baseURL: https://api.probecast.io/v1
  baseurl_source: declared
  description: The Me API from Probecast, for me.
  name: Probecast Me API
  slug: probecast-io-me-api
- baseURL: https://api.probecast.io/v1
  baseurl_source: declared
  description: The Monitors API from Probecast, for monitors.
  name: Probecast Monitors API
  slug: probecast-io-monitors-api
- baseURL: https://api.probecast.io/v1
  baseurl_source: declared
  description: The Signup API from Probecast, for signup.
  name: Probecast Signup API
  slug: probecast-io-signup-api
- baseURL: https://api.probecast.io/v1
  baseurl_source: declared
  description: The Status API from Probecast, for status.
  name: Probecast Status API
  slug: probecast-io-status-api
artifact_total: 18
asyncapis:
- description: ''
  name: Probecast Io Webhooks
  slug: probecast-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/probecast-io/rate-limits/probecast-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/probecast-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/probecast-io/plans/probecast-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/probecast-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/probecast-io/asyncapi/probecast-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/probecast-io-webhooks.yml
- group: build
  href: https://artifacts.apis.io/probecast-io/cli/probecast-io-cli.yml
  title: ''
  type: CLI
  url: cli/probecast-io-cli.yml
- group: design
  href: https://artifacts.apis.io/probecast-io/lifecycle/probecast-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/probecast-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/probecast-io/errors/probecast-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/probecast-io-error-codes.yml
- group: other
  href: https://artifacts.apis.io/probecast-io/overlays/probecast-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/probecast-io-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/probecast-io/mcp/probecast-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/probecast-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/probecast-io/mcp/probecast-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/probecast-io-mcp.yml
- group: build
  href: https://artifacts.apis.io/probecast-io/integrations/probecast-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/probecast-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/probecast-io/packages/probecast-io-packages.yml
  title: ''
  type: SDKs
  url: packages/probecast-io-packages.yml
- group: build
  href: https://artifacts.apis.io/probecast-io/packages/probecast-io-packages.yml
  title: ''
  type: Packages
  url: packages/probecast-io-packages.yml
- group: agent
  href: https://artifacts.apis.io/probecast-io/agentic-access/probecast-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/probecast-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/probecast-io/rules/probecast-io-rules.yml
  title: ''
  type: Spectral
  url: rules/probecast-io-rules.yml
- group: design
  href: https://artifacts.apis.io/probecast-io/json-ld/probecast-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/probecast-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/probecast-io/vocabulary/probecast-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/probecast-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/probecast-io/data-model/probecast-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/probecast-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/probecast-io/conventions/probecast-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/probecast-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/probecast-io/conventions/probecast-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/probecast-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://probecast.io/security
- group: design
  href: https://artifacts.apis.io/probecast-io/errors/probecast-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/probecast-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/probecast-io/conformance/probecast-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/probecast-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/probecast-io/llms/probecast-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/probecast-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/probecast-io/well-known/probecast-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/probecast-io-security.txt
- group: agent
  href: https://artifacts.apis.io/probecast-io/well-known/probecast-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/probecast-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/probecast-io/hosts/probecast-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/probecast-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/probecast-io/vendors/probecast-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/probecast-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://probecast.io/blog/install-probecast-pixel-setup-guide
- group: auth
  href: https://artifacts.apis.io/probecast-io/authentication/probecast-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/probecast-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/probecast-io/security/probecast-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/probecast-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/probecast-io/security/probecast-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/probecast-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://probecast.io/
- group: docs
  title: ''
  type: Documentation
  url: https://probecast.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://probecast.io/openapi.yaml
- group: company
  title: ''
  type: Blog
  url: https://probecast.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://probecast.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://probecast.io/signup
- group: start
  title: ''
  type: Login
  url: https://probecast.io/signin
- group: operate
  title: ''
  type: Support
  url: https://probecast.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://probecast.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://probecast.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://probecast.io/legal/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://probecast.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://probecast.io/security
- group: other
  title: ''
  type: DataResidency
  url: https://probecast.io/docs
- group: other
  title: ''
  type: ExitAssistance
  url: https://probecast.io/legal/dpa
created: '2026-12-25'
description: Probecast is an uptime and dependency monitoring service with monthly client reports, aimed at freelancers, dev studios and agencies who ship projects for clients. It watches websites, custom APIs, cron jobs (heartbeats) and public MCP servers, tracks third-party services from a public catalog, and publishes a REST API, a local MCP server and a CLI so coding agents can set up monitoring. Operated by FILIPE ALCANTARA, UNIPESSOAL LDA (Lisbon, Portugal) under the trading name Probecast.
image: https://probecast.io/logo.png
jsonld:
- class_count: 4
  name: Probecast Io Context
  property_count: 10
  slug: probecast-io-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 11 tools listed.
  name: Probecast MCP server
  slug: probecast-mcp-server
modified: '2026-12-25'
name: Probecast
nav: Providers
network: true
overview: 'Probecast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Catalog API, Clients API, Heartbeats API, and 5 more. Tagged areas include Company, Monitoring, Uptime Monitoring, Status Pages, and Heartbeats.


  The Probecast catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Probecast''s developer surface includes CLI, getting-started guide, authentication, documentation, API reference, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: Probecast Plans Pricing
  plan_count: 4
  slug: probecast-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: Probecast Rate Limits
  slug: probecast-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Probecast API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: probecast-io-rules
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.15
      facet: regulatory
      mean: 15.1
      score: 49.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.15
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 24.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.5
    developer_ergonomics: 62.8
    discoverability: 81.7
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Probecast Authentication
  slug: probecast-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Probecast Domain Security
  slug: probecast-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Probecast Vulnerability Disclosure
  slug: probecast-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: probecast-io
tags:
- Company
- Monitoring
- Uptime Monitoring
- Status Pages
- Heartbeats
- MCP
- Incident Management
- Agencies
website: https://probecast.io/
---
