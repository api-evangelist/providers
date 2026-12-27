---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 2
  name: Pipavia Agentic Access
  operation_count: 46
  slug: pipavia-com-agentic-access
  summary_line: 46 operations · 21 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://router.pipavia.com
  baseurl_source: declared
  description: The account API from Pipavia — 3 operation(s) for account.
  name: Pipavia Account API
  slug: pipavia-com-account-api
- baseURL: https://router.pipavia.com
  baseurl_source: declared
  description: The admin API from Pipavia — 6 operation(s) for admin.
  name: Pipavia Admin API
  slug: pipavia-com-admin-api
- baseURL: https://router.pipavia.com
  baseurl_source: declared
  description: The audit API from Pipavia — 4 operation(s) for audit.
  name: Pipavia Audit API
  slug: pipavia-com-audit-api
- baseURL: https://router.pipavia.com
  baseurl_source: declared
  description: The billing API from Pipavia — 3 operation(s) for billing.
  name: Pipavia Billing API
  slug: pipavia-com-billing-api
- baseURL: https://router.pipavia.com
  baseurl_source: declared
  description: The byok API from Pipavia — 2 operation(s) for byok.
  name: Pipavia Byok API
  slug: pipavia-com-byok-api
- baseURL: https://router.pipavia.com
  baseurl_source: declared
  description: The catalog API from Pipavia — 1 operation(s) for catalog.
  name: Pipavia Catalog API
  slug: pipavia-com-catalog-api
- baseURL: https://router.pipavia.com
  baseurl_source: declared
  description: The credits API from Pipavia — 5 operation(s) for credits.
  name: Pipavia Credits API
  slug: pipavia-com-credits-api
- baseURL: https://router.pipavia.com
  baseurl_source: declared
  description: The discovery API from Pipavia — 6 operation(s) for discovery.
  name: Pipavia Discovery API
  slug: pipavia-com-discovery-api
- baseURL: https://router.pipavia.com
  baseurl_source: declared
  description: The endpoints API from Pipavia — 2 operation(s) for endpoints.
  name: Pipavia Endpoints API
  slug: pipavia-com-endpoints-api
- baseURL: https://router.pipavia.com
  baseurl_source: declared
  description: The human API from Pipavia — 3 operation(s) for human.
  name: Pipavia Human API
  slug: pipavia-com-human-api
- baseURL: https://router.pipavia.com
  baseurl_source: declared
  description: The keys API from Pipavia — 2 operation(s) for keys.
  name: Pipavia Keys API
  slug: pipavia-com-keys-api
- baseURL: https://router.pipavia.com
  baseurl_source: declared
  description: The mcp API from Pipavia — 1 operation(s) for mcp.
  name: Pipavia MCP API
  slug: pipavia-com-mcp-api
- baseURL: https://router.pipavia.com
  baseurl_source: declared
  description: The meta API from Pipavia — 3 operation(s) for meta.
  name: Pipavia Meta API
  slug: pipavia-com-meta-api
- baseURL: https://router.pipavia.com
  baseurl_source: declared
  description: The routing API from Pipavia — 2 operation(s) for routing.
  name: Pipavia Routing API
  slug: pipavia-com-routing-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/pipavia-com/capabilities/pipavia-com-capability-edges.yml
  title: Pipavia Business Capability Map
  type: CapabilityMap
  url: capabilities/pipavia-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pipavia-com/agentic-access/pipavia-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pipavia-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pipavia-com/rules/pipavia-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pipavia-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pipavia-com/json-ld/pipavia-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pipavia-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pipavia-com/vocabulary/pipavia-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pipavia-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pipavia-com/data-model/pipavia-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pipavia-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pipavia-com/changelog/pipavia-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pipavia-com-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://mcp.pipavia.com/.well-known/conduit/status.json
- group: design
  href: https://artifacts.apis.io/pipavia-com/lifecycle/pipavia-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pipavia-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pipavia-com/errors/pipavia-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pipavia-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pipavia-com/conformance/pipavia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pipavia-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pipavia-com/llms/pipavia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pipavia-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pipavia-com/a2a/pipavia-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pipavia-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pipavia-com/mcp/pipavia-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pipavia-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pipavia-com/well-known/pipavia-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pipavia-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pipavia-com/hosts/pipavia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pipavia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pipavia-com/vendors/pipavia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pipavia-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nrupala
- group: operate
  title: ''
  type: ChangeLog
  url: https://pipavia.com/changelog
- group: auth
  href: https://artifacts.apis.io/pipavia-com/authentication/pipavia-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipavia-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pipavia-com/security/pipavia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipavia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pipavia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pipavia.com/docs
- group: company
  title: ''
  type: Blog
  url: https://pipavia.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://pipavia.com/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pipavia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pipavia.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://pipavia.com/support
created: '2026-11-21'
description: Pipavia builds Conduit, a one‑connector marketplace for AI agents that provides managed, hosted MCP connectors. It offers subscription tiers, spending‑policy controls, and a catalog of data connectors such as SEC filings. The service is operated by 2351485 ALBERTA INC. (AIMLDS) in Calgary, Canada, and processes payments via Stripe without storing card data.
image: https://pipavia.com/og-image.png
json_schemas:
- name: CreditsBalanceResponse
  property_count: 7
  slug: pipavia-com-credits-balance-response
- name: CreditsCheckoutResponse
  property_count: 3
  slug: pipavia-com-credits-checkout-response
- name: CreditsTopupRequest
  property_count: 4
  slug: pipavia-com-credits-topup-request
- name: CreditsWebhookResponse
  property_count: 3
  slug: pipavia-com-credits-webhook-response
- name: ReceiptRecord
  property_count: 16
  slug: pipavia-com-receipt-record
- name: StripeEvent
  property_count: 4
  slug: pipavia-com-stripe-event
jsonld:
- class_count: 16
  name: Pipavia Com Context
  property_count: 67
  slug: pipavia-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at router.pipavia.com.
  name: Pipavia MCP Server
  slug: pipavia-com-mcp-yml
modified: '2026-11-21'
name: Pipavia
nav: Providers
network: true
overview: 'Pipavia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Admin API, Audit API, and 11 more. Tagged areas include Artificial Intelligence, Marketplace, Data, MCP, and Connectors.


  The Pipavia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pipavia''s developer surface includes changelog, authentication, documentation, engineering blog, support, and 23 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Pipavia API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: pipavia-com-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.84
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pipavia Authentication
  slug: pipavia-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pipavia Domain Security
  slug: pipavia-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pipavia-com
tags:
- Artificial Intelligence
- Marketplace
- Data
- MCP
- Connectors
website: https://pipavia.com/
---
