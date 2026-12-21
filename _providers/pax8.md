---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: Pax8 Agentic Access
  operation_count: 102
  slug: pax8-agentic-access
  summary_line: 102 operations · 49 acting
api_count: 6
apis:
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: The Access Token that allows access to the Pax8 API
  name: Pax8 Access Token API
  slug: pax8-access-token-api
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: Companies represent the customers your organization serves through the Pax8 platform. Fetch a list of your company records, or a specific company by its companyId
  name: Pax8 Companies API
  slug: pax8-companies-api
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: Contacts represent the people who should be provided visibility into events such as provisioning
  name: Pax8 Contacts API
  slug: pax8-contacts-api
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: The Invoices API from Pax8 — 4 operation(s) for invoices.
  name: Pax8 Invoices API
  slug: pax8-invoices-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Library attachments API from Pax8 — 3 operation(s) for library attachments.
  name: Pax8 Library attachments API
  slug: pax8-library-attachments-api
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: Orders describe your purchases of Pax8 products. Endpoints let you create new product orders and query past purchases
  name: Pax8 Orders API
  slug: pax8-orders-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Preference attachments API from Pax8 — 2 operation(s) for preference attachments.
  name: Pax8 Preference attachments API
  slug: pax8-preference-attachments-api
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: The Products resource lets you fetch all the information required to complete an Order -- product descriptions, pricing, provisioning details, and the dependencies associated with each product
  name: Pax8 Products API
  slug: pax8-products-api
- baseURL: https://api.pax8.com/v2
  baseurl_source: contract
  description: The Provision Attempts API from Pax8 — 3 operation(s) for provision attempts.
  name: Pax8 Provision Attempts API
  slug: pax8-provision-attempts-api
- baseURL: https://api.pax8.com/v2
  baseurl_source: contract
  description: The Provision Details API from Pax8 — 3 operation(s) for provision details.
  name: Pax8 Provision Details API
  slug: pax8-provision-details-api
- baseURL: https://api.pax8.com/v2
  baseurl_source: contract
  description: The Provision Requests API from Pax8 — 3 operation(s) for provision requests.
  name: Pax8 Provision Requests API
  slug: pax8-provision-requests-api
- baseURL: https://api.pax8.com/v2
  baseurl_source: contract
  description: The Provision Results API from Pax8 — 3 operation(s) for provision results.
  name: Pax8 Provision Results API
  slug: pax8-provision-results-api
- baseURL: https://api.pax8.com/v2
  baseurl_source: contract
  description: The Provisioners API from Pax8 — 5 operation(s) for provisioners.
  name: Pax8 Provisioners API
  slug: pax8-provisioners-api
- baseURL: https://api.pax8.com/v2
  baseurl_source: contract
  description: The Provisioning Simulations API from Pax8 — 1 operation(s) for provisioning simulations.
  name: Pax8 Provisioning Simulations API
  slug: pax8-provisioning-simulations-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Quote access list API from Pax8 — 2 operation(s) for quote access list.
  name: Pax8 Quote access list API
  slug: pax8-quote-access-list-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Quote attachments API from Pax8 — 3 operation(s) for quote attachments.
  name: Pax8 Quote attachments API
  slug: pax8-quote-attachments-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Quote line items API from Pax8 — 3 operation(s) for quote line items.
  name: Pax8 Quote line items API
  slug: pax8-quote-line-items-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Quote preferences API from Pax8 — 1 operation(s) for quote preferences.
  name: Pax8 Quote preferences API
  slug: pax8-quote-preferences-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Quote sections API from Pax8 — 1 operation(s) for quote sections.
  name: Pax8 Quote sections API
  slug: pax8-quote-sections-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Quotes API from Pax8 — 3 operation(s) for quotes.
  name: Pax8 Quotes API
  slug: pax8-quotes-api
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: Subscriptions describe terms of service, including price and the billing start/end dates for a specified product/company combination. Resources let you update, cancel, and fetch details of existing su
  name: Pax8 Subscriptions API
  slug: pax8-subscriptions-api
- baseURL: https://api.pax8.com/api/v2
  baseurl_source: contract
  description: The Topic Definitions API from Pax8 — 1 operation(s) for topic definitions.
  name: Pax8 Topic Definitions API
  slug: pax8-topic-definitions-api
- baseURL: https://api.pax8.com/v2/usage
  baseurl_source: contract
  description: The Usage Lines API from Pax8 — 2 operation(s) for usage lines.
  name: Pax8 Usage Lines API
  slug: pax8-usage-lines-api
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: The Usage Summaries API from Pax8 — 3 operation(s) for usage summaries.
  name: Pax8 Usage Summaries API
  slug: pax8-usage-summaries-api
- baseURL: https://api.pax8.com/api/v2
  baseurl_source: contract
  description: The Webhook Logs API from Pax8 — 3 operation(s) for webhook logs.
  name: Pax8 Webhook Logs API
  slug: pax8-webhook-logs-api
- baseURL: https://api.pax8.com/api/v2
  baseurl_source: contract
  description: The Webhooks API from Pax8 — 8 operation(s) for webhooks.
  name: Pax8 Webhooks API
  slug: pax8-webhooks-api
artifact_total: 63
asyncapis:
- description: ''
  name: Pax8 Webhooks
  slug: pax8-webhooks
collections:
- collection_type: open
  name: Authentication Access Token API
  slug: open-pax8-access-token-api
- collection_type: open
  name: Authentication Access Token Companies API
  slug: open-pax8-companies-api
- collection_type: open
  name: Authentication Access Token Contacts API
  slug: open-pax8-contacts-api
- collection_type: open
  name: Authentication Access Token Invoices API
  slug: open-pax8-invoices-api
- collection_type: open
  name: Authentication Access Token Library attachments API
  slug: open-pax8-library-attachments-api
- collection_type: open
  name: Authentication Access Token Orders API
  slug: open-pax8-orders-api
- collection_type: open
  name: Authentication Access Token Preference attachments API
  slug: open-pax8-preference-attachments-api
- collection_type: open
  name: Authentication Access Token Products API
  slug: open-pax8-products-api
- collection_type: open
  name: Authentication Access Token Provision Attempts API
  slug: open-pax8-provision-attempts-api
- collection_type: open
  name: Authentication Access Token Provision Details API
  slug: open-pax8-provision-details-api
- collection_type: open
  name: Authentication Access Token Provision Requests API
  slug: open-pax8-provision-requests-api
- collection_type: open
  name: Authentication Access Token Provision Results API
  slug: open-pax8-provision-results-api
- collection_type: open
  name: Authentication Access Token Provisioners API
  slug: open-pax8-provisioners-api
- collection_type: open
  name: Authentication Access Token Provisioning Simulations API
  slug: open-pax8-provisioning-simulations-api
- collection_type: open
  name: Authentication Access Token Quote access list API
  slug: open-pax8-quote-access-list-api
- collection_type: open
  name: Authentication Access Token Quote attachments API
  slug: open-pax8-quote-attachments-api
- collection_type: open
  name: Authentication Access Token Quote line items API
  slug: open-pax8-quote-line-items-api
- collection_type: open
  name: Authentication Access Token Quote preferences API
  slug: open-pax8-quote-preferences-api
- collection_type: open
  name: Authentication Access Token Quote sections API
  slug: open-pax8-quote-sections-api
- collection_type: open
  name: Authentication Access Token Quotes API
  slug: open-pax8-quotes-api
- collection_type: open
  name: Authentication Access Token Subscriptions API
  slug: open-pax8-subscriptions-api
- collection_type: open
  name: Authentication Access Token Topic Definitions API
  slug: open-pax8-topic-definitions-api
- collection_type: open
  name: Authentication Access Token Usage Lines API
  slug: open-pax8-usage-lines-api
- collection_type: open
  name: Authentication Access Token Usage Summaries API
  slug: open-pax8-usage-summaries-api
- collection_type: open
  name: Authentication Access Token Webhook Logs API
  slug: open-pax8-webhook-logs-api
- collection_type: open
  name: Authentication Access Token Webhooks API
  slug: open-pax8-webhooks-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.pax8.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.pax8.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.pax8.com/
- group: other
  href: https://artifacts.apis.io/pax8/capabilities/pax8-capability-edges.yml
  title: Pax8 Business Capability Map
  type: CapabilityMap
  url: capabilities/pax8-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devx.pax8.com/
- group: docs
  title: ''
  type: Documentation
  url: https://devx.pax8.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://devx.pax8.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://devx.pax8.com/docs/public-api-details
- group: auth
  href: https://artifacts.apis.io/pax8/authentication/pax8-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pax8-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pax8/scopes/pax8-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pax8-scopes.yml
- group: auth
  href: https://artifacts.apis.io/pax8/security/pax8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pax8-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pax8/security/pax8-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pax8-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.pax8.com/
- group: operate
  href: https://artifacts.apis.io/pax8/changelog/pax8-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pax8-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pax8.com/
- group: design
  href: https://artifacts.apis.io/pax8/lifecycle/pax8-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pax8-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/pax8/llms/pax8-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pax8-llms.txt
- group: agent
  href: https://artifacts.apis.io/pax8/mcp/pax8-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pax8-mcp.yml
- group: design
  href: https://artifacts.apis.io/pax8/errors/pax8-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pax8-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pax8/conventions/pax8-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pax8-conventions.yml
- group: design
  href: https://artifacts.apis.io/pax8/conformance/pax8-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pax8-conformance.yml
- group: design
  href: https://artifacts.apis.io/pax8/data-model/pax8-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pax8-data-model.yml
- group: start
  href: https://artifacts.apis.io/pax8/sandbox/pax8-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pax8-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/pax8/agentic-access/pax8-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pax8-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pax8/asyncapi/pax8-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pax8-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/pax8/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/pax8/overlays/pax8-partner-endpoints-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pax8-partner-endpoints-overlay.yaml
- group: company
  title: ''
  type: Blog
  url: https://www.pax8.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.pax8.com/en-us/support/
- group: start
  title: ''
  type: SignUp
  url: https://pages.pax8.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.pax8.com/
created: '2026-07-17'
description: 'Pax8 is a cloud commerce marketplace that lets managed service providers (MSPs), managed IT providers, and software vendors discover, buy, sell, provision, and manage cloud software and subscriptions for small and midsize businesses. The Pax8 Public API automates the full commerce lifecycle: creating and managing partner companies and contacts, browsing the product catalog, placing and updating orders, managing subscription lifecycle changes, billing and invoice reconciliation, quoting (CPQ), vendor provisioning and usage reporting, and event-driven webhooks. APIs authenticate with OAuth2 client-credentials over api.pax8.com, and an official hosted MCP server exposes the marketplace to AI agents. Pax8 connects 47,000+ partners with hundreds of vendors serving 800,000+ SMBs. Backed by SoftBank Vision Fund.'
image: https://www.pax8.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at app.pax8.com over HTTP.
  name: Pax8 MCP Server
  slug: pax8
modified: '2026-10-06'
name: Pax8
nav: Providers
network: true
overview: 'Pax8 publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Access Token API, Companies API, Contacts API, and 23 more. Tagged areas include Company, Enterprise, Cloud Marketplace, MSP, and Distribution.


  The Pax8 catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Pax8''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, changelog, sandbox, and 24 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Pax8 API Rules
  rule_count: 54
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 15
  slug: pax8-rules
scopes:
- name: Pax8 Scopes
  scope_count: 4
  slug: pax8-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.37
  coverage:
    artifact_dirs: 30
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.6
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 63.4
    developer_ergonomics: 45.9
    discoverability: 78.6
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 69.2
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pax8/pax8-2026-08-07T191618.png
security:
- kind: authentication
  name: Pax8 Authentication
  slug: pax8-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Pax8 Domain Security
  slug: pax8-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pax8 Trust Center
  slug: pax8-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, PCI DSS, Cyber Essentials, HIPAA, GDPR
skill_count: 3
skills:
- name: Manage a subscription
  slug: pax8-manage-subscription
- name: Order a product for a company
  slug: pax8-order-a-product
- name: Subscribe to Pax8 events
  slug: pax8-subscribe-to-events
slug: pax8
tags:
- Company
- Enterprise
- Cloud Marketplace
- MSP
- Distribution
- Provisioning
- Billing
- Quoting
- Subscription
- Webhook
website: https://www.pax8.com/
---
