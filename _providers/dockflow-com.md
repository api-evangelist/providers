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
    error_semantics: derived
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
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Dockflow Agentic Access
  operation_count: 12
  slug: dockflow-com-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.dockflow.com
  baseurl_source: declared
  description: Upload, list, update and delete the documents attached to a Dockflow tradeflow, such as bills of lading, invoices, packing lists and certificates, using an API key with the downstream scope.
  name: Dockflow Documents API
  slug: dockflow-com-v3document-api
- baseURL: https://api.dockflow.com
  baseurl_source: declared
  description: Create, update and delete tradeflows, a shipment with its containers, bill of lading, booking, carrier and parties, which Dockflow then tracks. Needs an API key with the downstream scope.
  name: Dockflow Tradeflows API
  slug: dockflow-com-v3downstream-api
- baseURL: https://api.dockflow.com
  baseurl_source: declared
  description: 'Poll the tracking data Dockflow resolved for your tradeflows: milestone events, locations, containers, shipment details and vessels, changed since a timestamp and paged with a cursor. Can also be push'
  name: Dockflow Upstream API
  slug: dockflow-com-v3upstream-api
- baseURL: https://api.dockflow.com
  baseurl_source: declared
  description: Search one shipment by container, bill of lading or booking number for the embeddable Dockflow tracking widget, using a widget-scoped API key.
  name: Dockflow Widget API
  slug: dockflow-com-widgetsearch-api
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
- description: 'Hosted remote MCP server that lets ChatGPT, Claude, Microsoft Copilot and Gemini Enterprise search containers and shipments and draft, approve and submit carrier bookings with a Dockflow account over '
  name: Dockflow MCP Server
  slug: dockflow-com-mcp-server
artifact_total: 27
common:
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
  type: ToolCrosswalk
  url: mcp/dockflow-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dockflow-com/mcp/dockflow-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dockflow-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/dockflow-com/capabilities/dockflow-com-capability-edges.yml
  title: Dockflow Business Capability Map
  type: CapabilityMap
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
- group: auth
  title: ''
  type: Compliance
  url: https://trust.dockflow.com/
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
  type: Hosts
  url: hosts/dockflow-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dockflow-com/vendors/dockflow-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dockflow-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dockflow.com
- group: auth
  title: ''
  type: Security
  url: https://dockflow.com/booking/security/
- group: docs
  title: ''
  type: APIReference
  url: https://dockflow.com/developers/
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
created: '2026-12-02'
description: Dockflow is a container visibility platform for freight forwarders, shippers and logistics teams. It tracks ocean containers from carrier, terminal and AIS data, raises free-time and demurrage alerts, handles shipment documents and lets teams book with carriers. Its v3 REST API sends tradeflows and documents in and reads tracking events back by polling or webhook, with self-serve API keys created in the API Console per environment and scope. Dockflow also runs a hosted MCP server for AI assistants, an embeddable tracking widget and compatibility APIs for teams migrating from ShipsGo, project44, Windward and Cargoes Flow. New users start with a free demo.
image: https://dockflow.com/og/home.png
json_schemas:
- name: DocumentUpdate
  property_count: 3
  slug: dockflow-com-document-update
- name: DocumentUpload
  property_count: 6
  slug: dockflow-com-document-upload
- name: DocumentUploadUrlRequest
  property_count: 5
  slug: dockflow-com-document-upload-url-request
- name: DownstreamTradeflow
  property_count: 29
  slug: dockflow-com-downstream-tradeflow
- name: UpstreamRecord
  property_count: 13
  slug: dockflow-com-upstream-record
- name: WidgetSearchResult
  property_count: 9
  slug: dockflow-com-widget-search-result
jsonld:
- class_count: 14
  name: Dockflow Com Context
  property_count: 68
  slug: dockflow-com-context
layout: provider
mcp_servers:
- description: Dockflow runs a hosted remote MCP server for its customers (OAuth, signed in with a Dockflow account) at https://mcp.dockflow.com/mcp, advertised in https://dockflow.com/.well-known/api-catalog, and a
  name: Dockflow MCP servers
  slug: dockflow-mcp-servers
modified: '2026-12-07'
name: Dockflow
nav: Providers
network: true
overview: 'Dockflow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Documents API, Tradeflows API, Upstream API, and 6 more. Tagged areas include Shipping, Logistics, Container Tracking, Freight Forwarding, and Supply Chain.


  The Dockflow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dockflow''s developer surface includes API reference, authentication, documentation, support, engineering blog, and 31 more developer resources.'
plans:
- name: Dockflow Plans Pricing
  plan_count: 0
  slug: dockflow-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Dockflow Rate Limits
  slug: dockflow-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Dockflow API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: dockflow-com-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.75
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 45.9
    discoverability: 85.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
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
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 2
skills:
- name: dockflow-track-tradeflow
  slug: dockflow-com-track-tradeflow
- name: dockflow-widget-search
  slug: dockflow-com-widget-search
slug: dockflow-com
tags:
- Shipping
- Logistics
- Container Tracking
- Freight Forwarding
- Supply Chain
website: https://dockflow.com/
---
