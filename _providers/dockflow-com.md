---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: false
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
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Dockflow Agentic Access
  operation_count: 12
  slug: dockflow-com-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 3
apis:
- description: 'A compatibility API that answers in the shape of the ShipsGo API so teams migrating from ShipsGo to Dockflow container tracking can point existing integrations at Dockflow. Listed in the Dockflow API '
  name: Dockflow ShipsGo Compatibility API
  slug: dockflow-com-shipsgo-compatibility-api
- description: 'A compatibility API that answers in the shape of the project44 API so teams migrating from project44 to Dockflow container tracking can point existing integrations at Dockflow. Listed in the Dockflow '
  name: Dockflow project44 Compatibility API
  slug: dockflow-com-project44-compatibility-api
- description: A compatibility API that answers in the shape of the Windward API so teams migrating from Windward to Dockflow container tracking can point existing integrations at Dockflow. Listed in the Dockflow AP
  name: Dockflow Windward Compatibility API
  slug: dockflow-com-windward-compatibility-api
- description: A compatibility API that answers in the shape of the Cargoes Flow API so teams migrating from Cargoes Flow to Dockflow container tracking can point existing integrations at Dockflow. Listed in the Doc
  name: Dockflow Cargoes Flow Compatibility API
  slug: dockflow-com-cargoes-flow-compatibility-api
- baseURL: https://api.dockflow.com
  baseurl_source: declared
  description: Upload, list, update and delete the documents attached to a tradeflow (bills of lading, invoices, packing lists, certificates). Needs the `downstream` scope.
  name: Dockflow Documents API
  slug: dockflow-com-documents-api
- baseURL: https://api.dockflow.com
  baseurl_source: declared
  description: 'Create, update and delete tradeflows: a shipment with its containers, bill of lading, booking, carrier and parties. Dockflow then tracks it. Needs the `downstream` scope.'
  name: Dockflow Tradeflows API
  slug: dockflow-com-tradeflows-api
- baseURL: https://api.dockflow.com
  baseurl_source: declared
  description: 'Poll the tracking data Dockflow resolved for your tradeflows: milestone events, locations, containers, shipment details and vessels, changed since a timestamp and paged with a cursor. No request rate '
  name: Dockflow Upstream API
  slug: dockflow-com-upstream-api
- baseURL: https://api.dockflow.com
  baseurl_source: declared
  description: Search one shipment by container, bill of lading or booking number for the embeddable tracking widget. Needs the `widget` scope, which a key cannot combine with other scopes.
  name: Dockflow Widget API
  slug: dockflow-com-widget-api
- baseURL: https://mcp.dockflow.com
  baseurl_source: declared
  description: The Authorize API from Dockflow, for authorize.
  name: Dockflow Authorize API
  slug: dockflow-com-authorize-api
- baseURL: https://mcp.dockflow.com
  baseurl_source: declared
  description: The Callback API from Dockflow, for callback.
  name: Dockflow Callback API
  slug: dockflow-com-callback-api
- baseURL: https://mcp.dockflow.com
  baseurl_source: declared
  description: The Device Auth API from Dockflow, for device auth.
  name: Dockflow Device Auth API
  slug: dockflow-com-device-auth-api
- baseURL: https://mcp.dockflow.com
  baseurl_source: declared
  description: The Dockflow MCP Proxy API from Dockflow, for dockflow mcp proxy.
  name: Dockflow Dockflow MCP Proxy API
  slug: dockflow-com-dockflow-mcp-proxy-api
- baseURL: https://mcp.dockflow.com
  baseurl_source: declared
  description: The Health API from Dockflow, for health.
  name: Dockflow Health API
  slug: dockflow-com-health-api
- baseURL: https://mcp.dockflow.com
  baseurl_source: declared
  description: The Logout API from Dockflow, for logout.
  name: Dockflow Logout API
  slug: dockflow-com-logout-api
- baseURL: https://mcp.dockflow.com
  baseurl_source: declared
  description: The Public API from Dockflow, for public.
  name: Dockflow Public API
  slug: dockflow-com-public-api
- baseURL: https://mcp.dockflow.com
  baseurl_source: declared
  description: The Register API from Dockflow, for register.
  name: Dockflow Register API
  slug: dockflow-com-register-api
- baseURL: https://mcp.dockflow.com
  baseurl_source: declared
  description: The Token API from Dockflow, for token.
  name: Dockflow Token API
  slug: dockflow-com-token-api
- baseURL: https://mcp.dockflow.com
  baseurl_source: declared
  description: The .well Known API from Dockflow, for .well known.
  name: Dockflow .well Known API
  slug: dockflow-com-well-known-api
artifact_total: 42
asyncapis:
- description: ''
  name: Dockflow Com Webhooks
  slug: dockflow-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/dockflow-com/asyncapi/dockflow-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dockflow-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dockflow-com/components/dockflow-com-components.yml
  title: ''
  type: Components
  url: components/dockflow-com-components.yml
- group: operate
  href: https://artifacts.apis.io/dockflow-com/changelog/dockflow-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dockflow-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/dockflow-com/conventions/dockflow-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dockflow-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/dockflow-com/conventions/dockflow-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dockflow-com-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.dockflow.com/api-documentation/start/
- group: design
  href: https://artifacts.apis.io/dockflow-com/lifecycle/dockflow-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dockflow-com-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/dockflow-com/overlays/dockflow-com-v3document-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dockflow-com-v3document-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dockflow-com/llms/dockflow-com-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dockflow-com-docs-llms.txt
- group: build
  href: https://artifacts.apis.io/dockflow-com/integrations/dockflow-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dockflow-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/dockflow-com/packages/dockflow-com-packages.yml
  title: ''
  type: Packages
  url: packages/dockflow-com-packages.yml
- group: operate
  href: https://artifacts.apis.io/dockflow-com/rate-limits/dockflow-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dockflow-com-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/dockflow-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/dockflow-com/mcp/dockflow-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dockflow-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dockflow-com/mcp/dockflow-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dockflow-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/dockflow-com/capabilities/dockflow-com-capability-edges.yml
  title: Dockflow Business Capability Map
  type: X-CapabilityMap
  url: capabilities/dockflow-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/dockflow-com/well-known/dockflow-com-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dockflow-com-trust-security.txt
- group: agent
  href: https://artifacts.apis.io/dockflow-com/agentic-access/dockflow-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dockflow-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dockflow-com/rules/dockflow-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dockflow-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dockflow-com/json-ld/dockflow-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dockflow-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/dockflow-com/vocabulary/dockflow-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dockflow-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dockflow-com/data-model/dockflow-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dockflow-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/dockflow-com/errors/dockflow-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dockflow-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dockflow-com/conformance/dockflow-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dockflow-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dockflow-com/llms/dockflow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dockflow-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/dockflow-com/well-known/dockflow-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dockflow-com-security.txt
- group: agent
  href: https://artifacts.apis.io/dockflow-com/well-known/dockflow-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dockflow-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dockflow-com/hosts/dockflow-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dockflow-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dockflow-com/vendors/dockflow-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dockflow-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dockflow.com
- group: auth
  title: ''
  type: Security
  url: https://dockflow.com/booking/security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Dockflow
- group: auth
  href: https://artifacts.apis.io/dockflow-com/authentication/dockflow-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dockflow-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dockflow-com/security/dockflow-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dockflow-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dockflow-com/security/dockflow-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dockflow-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dockflow-com/security/dockflow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dockflow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dockflow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dockflow.com/
- group: operate
  title: ''
  type: Support
  url: https://support.dockflow.com/
- group: company
  title: ''
  type: Blog
  url: https://dockflow.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dockflow.com/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dockflow.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dockflow.com/api-reference/
- group: start
  title: ''
  type: Login
  url: https://console.dockflow.com/
- group: other
  title: ''
  type: APICatalog
  url: https://dockflow.com/.well-known/api-catalog
- group: build
  title: Dockflow client libraries
  type: SDKs
  url: https://docs.dockflow.com/api/sdk/
- group: build
  title: Dockflow SDKs source
  type: SourceCode
  url: https://github.com/Dockflow/dockflow-sdks
- group: start
  title: Getting started (Dockflow API v3)
  type: GettingStarted
  url: https://docs.dockflow.com/api/start/
- group: start
  title: Dockflow API Console guide
  type: Console
  url: https://docs.dockflow.com/api/console/
- group: start
  href: https://artifacts.apis.io/dockflow-com/sandbox/dockflow-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dockflow-com-sandbox.yml
- group: start
  title: UAT / test environment
  type: Sandbox
  url: https://docs.dockflow.com/api/uat/
- group: design
  title: Webhook delivery
  type: Webhooks
  url: https://docs.dockflow.com/api/upstream/
- group: operate
  title: Dockflow API changelog
  type: ChangeLog
  url: https://docs.dockflow.com/api/changelog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.dockflow.com/legal/general-terms/
- group: operate
  title: Dockflow Community
  type: Community
  url: https://community.dockflow.com/
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.dockflow.com/#tc-subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://trust.dockflow.com/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://trust.dockflow.com/
- group: other
  title: ''
  type: ExitAssistance
  url: https://trust.dockflow.com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dockflow.com/privacy-policy/
- group: auth
  title: Dockflow Trust Center
  type: TrustCenter
  url: https://dockflow.com/trust/
- group: operate
  title: ''
  type: Contact
  url: https://dockflow.com/contact-us/
- group: company
  title: ''
  type: About
  url: https://dockflow.com/about-us/
- group: start
  title: Book a demo
  type: X-Demo
  url: https://dockflow.com/landing/book-a-demo/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dockflow/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCcN7o5rlRwJAMDcmB4shOgg
- group: company
  title: ''
  type: Twitter
  url: https://x.com/dockflow
created: '2026-12-02'
description: Dockflow is a container visibility platform for freight forwarders, shippers and logistics teams. It tracks ocean containers from carrier, terminal and AIS data, raises free-time and demurrage alerts and handles shipment documents. Its v3 REST API sends tradeflows and documents in and reads tracking events back by polling or webhook, with official SDKs for TypeScript, Python, C#, Java and PHP and a UAT sandbox with mock tracking. Account holders create API keys in the API Console per environment and scope. Dockflow also runs a hosted MCP server for AI assistants, an embeddable tracking widget and compatibility APIs for teams migrating from ShipsGo, project44, Windward and Cargoes Flow. Pricing is not published; new customers start with a demo.
image: https://dockflow.com/og/home.png
json_schemas:
- name: DocumentUpdate
  property_count: 4
  slug: dockflow-com-document-update
- name: DocumentUpload
  property_count: 7
  slug: dockflow-com-document-upload
- name: DocumentUploadUrlRequest
  property_count: 6
  slug: dockflow-com-document-upload-url-request
- name: DownstreamTradeflow
  property_count: 29
  slug: dockflow-com-downstream-tradeflow
- name: NotifyRequest
  property_count: 5
  slug: dockflow-com-notify-request
- name: TrackRequest
  property_count: 5
  slug: dockflow-com-track-request
- name: UpstreamRecord
  property_count: 14
  slug: dockflow-com-upstream-record
- name: WidgetSearchResult
  property_count: 9
  slug: dockflow-com-widget-search-result
jsonld:
- class_count: 14
  name: Dockflow Com Context
  property_count: 70
  slug: dockflow-com-context
layout: provider
mcp_servers:
- description: Dockflow runs a hosted remote MCP server for its customers (OAuth with a Dockflow account) at https://mcp.dockflow.com/mcp, listed as com.dockflow/mcp in the official MCP Registry, a public no-account
  name: Dockflow MCP servers
  slug: dockflow-mcp-servers
modified: '2026-12-24'
name: Dockflow
nav: Providers
network: true
overview: 'Dockflow publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Documents API, Tradeflows API, Upstream API, and 15 more. Tagged areas include Shipping, Logistics, Container Tracking, Freight Forwarding, and Supply Chain.


  The Dockflow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Dockflow''s developer surface includes changelog, authentication, documentation, support, engineering blog, API reference, getting-started guide, and 60 more developer resources.'
plans:
- name: Dockflow Plans Pricing
  plan_count: 0
  slug: dockflow-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Dockflow Rate Limits
  slug: dockflow-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Dockflow API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 6
  slug: dockflow-com-rules
score:
  band: exemplar
  composite: 70.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.18
      facet: regulatory
      mean: 15.1
      score: 56.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.36
  coverage:
    artifact_dirs: 33
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 14.6
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 68.6
    developer_ergonomics: 71.5
    discoverability: 90.0
    operational_transparency: 85.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 56.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Dockflow Authentication
  slug: dockflow-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dockflow Domain Security
  slug: dockflow-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dockflow Vulnerability Disclosure
  slug: dockflow-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Dockflow Trust Center
  slug: dockflow-com-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: dockflow-manage-documents
  slug: dockflow-com-manage-documents
  url: https://artifacts.apis.io/dockflow-com/skills/dockflow-com-manage-documents.md
- name: dockflow-receive-shipment-updates
  slug: dockflow-com-receive-shipment-updates
  url: https://artifacts.apis.io/dockflow-com/skills/dockflow-com-receive-shipment-updates.md
- name: dockflow-remove-tradeflow
  slug: dockflow-com-remove-tradeflow
  url: https://artifacts.apis.io/dockflow-com/skills/dockflow-com-remove-tradeflow.md
- name: dockflow-track-tradeflow
  slug: dockflow-com-track-tradeflow
  url: https://artifacts.apis.io/dockflow-com/skills/dockflow-com-track-tradeflow.md
- name: dockflow-widget-search
  slug: dockflow-com-widget-search
  url: https://artifacts.apis.io/dockflow-com/skills/dockflow-com-widget-search.md
slug: dockflow-com
tags:
- Shipping
- Logistics
- Container Tracking
- Freight Forwarding
- Supply Chain
website: https://dockflow.com/
---
