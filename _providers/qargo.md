---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
  score: 39.1
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 64
  human_in_the_loop: 7
  name: Qargo Agentic Access
  operation_count: 114
  slug: qargo-agentic-access
  summary_line: 114 operations · 64 acting · 7 human-in-the-loop
api_count: 1
apis:
- description: Fleet dispatch and subcontractor-specific endpoints for transportation management.
  name: Qargo Subcontractor API
  slug: qargo-subcontractor-api
- description: Customer portal endpoints for order tracking, status monitoring and customer-facing operations.
  name: Qargo Customer API
  slug: qargo-customer-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Accounting API from Qargo — 33 operation(s) for api / accounting.
  name: Qargo API / Accounting API
  slug: qargo-api-accounting-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Authentication API from Qargo — 1 operation(s) for api / authentication.
  name: Qargo API / Authentication API
  slug: qargo-api-authentication-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Company API from Qargo — 6 operation(s) for api / company.
  name: Qargo API / Company API
  slug: qargo-api-company-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Document API from Qargo — 2 operation(s) for api / document.
  name: Qargo API / Document API
  slug: qargo-api-document-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Order API from Qargo — 8 operation(s) for api / order.
  name: Qargo API / Order API
  slug: qargo-api-order-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Resource API from Qargo — 8 operation(s) for api / resource.
  name: Qargo API / Resource API
  slug: qargo-api-resource-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Task API from Qargo — 3 operation(s) for api / task.
  name: Qargo API / Task API
  slug: qargo-api-task-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The API / Trip API from Qargo — 3 operation(s) for api / trip.
  name: Qargo API / Trip API
  slug: qargo-api-trip-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The System API from Qargo — 1 operation(s) for system.
  name: Qargo System API
  slug: qargo-system-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Required role: `API_ACCOUNTING`. See [Accounting](/docs/section/accounting) for more information.'
  name: Qargo Use case / Accounting API
  slug: qargo-use-case-accounting-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'This section provides an overview of all available methods to import documents into Qargo. ![Document import paths overview](/docs/static/document_import_overview.svg) ### Document import methods Ther'
  name: Qargo Use case / Document import API
  slug: qargo-use-case-document-import-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Required api role: not applicable Purpose: This interface allows an external party to send e-invoices in a structured format. A [webhook](/docs/use-case-e-invoicing/e-invoicing-webhook) can be used to'
  name: Qargo Use case / E-invoicing API
  slug: qargo-use-case-e-invoicing-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Required api role: not applicable (push/push) Purpose: This interface allows an external party to integrate with driver apps and on board computer systems. The fleet dispatch uses a push/push model: Q'
  name: Qargo Use case / Fleet dispatch API
  slug: qargo-use-case-fleet-dispatch-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Note: this is currently only a specification meant as a preview. Implementation is still pending.'
  name: Qargo Use case / Intermodal [partner] API
  slug: qargo-use-case-intermodal-partner-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Required api role: not applicable (push/push) Purpose: This interface allows an external party to integrate with warehouse management systems and location booking platforms. The location booking uses '
  name: Qargo Use case / Location booking API
  slug: qargo-use-case-location-booking-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Required api role: `API_ORDER` All endpoints related to order creation and status retrieval/subscription. ### Getting started See [this section](/docs/section/transport-order-creation-and-status) to g'
  name: Qargo Use case / Order API
  slug: qargo-use-case-order-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Required api role: not applicable (push/push) Purpose: This interface allows an external party to integrate with 3rd party transport management systems for subcontracting. The subcontractor dispatch u'
  name: Qargo Use case / Subcontractor dispatch API
  slug: qargo-use-case-subcontractor-dispatch-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The Use case / Tracking API from Qargo — 1 operation(s) for use case / tracking.
  name: Qargo Use case / Tracking API
  slug: qargo-use-case-tracking-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: 'Required api role: `API_TRIP` Purpose: This interface allows an external system (e.g. a route optimisation tool) to send fully planned trips into Qargo. When a trip payload arrives, Qargo creates or u'
  name: Qargo Use case / Trip import API
  slug: qargo-use-case-trip-import-api
- baseURL: https://api.qargo.com
  baseurl_source: declared
  description: The Use case / Visibility API from Qargo — 2 operation(s) for use case / visibility.
  name: Qargo Use case / Visibility API
  slug: qargo-use-case-visibility-api
artifact_total: 57
asyncapis:
- description: ''
  name: Qargo Webhooks
  slug: qargo-webhooks
collections:
- collection_type: open
  name: Qargo TMS API / Accounting API
  slug: open-qargo-api-accounting-api
- collection_type: open
  name: Qargo TMS API / Accounting API / Authentication API
  slug: open-qargo-api-authentication-api
- collection_type: open
  name: Qargo TMS API / Accounting API / Company API
  slug: open-qargo-api-company-api
- collection_type: open
  name: Qargo TMS API / Accounting API / Document API
  slug: open-qargo-api-document-api
- collection_type: open
  name: Qargo TMS API / Accounting API / Order API
  slug: open-qargo-api-order-api
- collection_type: open
  name: Qargo TMS API / Accounting API / Resource API
  slug: open-qargo-api-resource-api
- collection_type: open
  name: Qargo TMS API / Accounting API / Task API
  slug: open-qargo-api-task-api
- collection_type: open
  name: Qargo TMS API / Accounting API / Trip API
  slug: open-qargo-api-trip-api
- collection_type: open
  name: Qargo TMS API / Accounting System API
  slug: open-qargo-system-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Accounting API
  slug: open-qargo-use-case-accounting-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Customer portal API
  slug: open-qargo-use-case-customer-portal-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Document import API
  slug: open-qargo-use-case-document-import-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / E-invoicing API
  slug: open-qargo-use-case-e-invoicing-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Fleet dispatch API
  slug: open-qargo-use-case-fleet-dispatch-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Intermodal [partner] API
  slug: open-qargo-use-case-intermodal-partner-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Location booking API
  slug: open-qargo-use-case-location-booking-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Master data sync API
  slug: open-qargo-use-case-master-data-sync-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Order API
  slug: open-qargo-use-case-order-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Subcontractor dispatch API
  slug: open-qargo-use-case-subcontractor-dispatch-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Tracking API
  slug: open-qargo-use-case-tracking-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Trip import API
  slug: open-qargo-use-case-trip-import-api
- collection_type: open
  name: Qargo TMS API / Accounting Use case / Visibility API
  slug: open-qargo-use-case-visibility-api
- collection_type: open
  name: Qargo TMS API / Accounting Webhooks / Inbound API
  slug: open-qargo-webhooks-inbound-api
- collection_type: open
  name: Qargo TMS API / Accounting Webhooks / Outbound API
  slug: open-qargo-webhooks-outbound-api
common:
- group: commercial
  href: https://artifacts.apis.io/qargo/plans/qargo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qargo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/qargo/capabilities/qargo-capability-edges.yml
  title: Qargo Business Capability Map
  type: CapabilityMap
  url: capabilities/qargo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/qargo/overlays/qargo-tms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/qargo-tms-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.qargo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.qargo.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.qargo.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.qargo.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.qargo.com/docs/section/authentication/the-api-call-to-request-tokens
- group: auth
  href: https://artifacts.apis.io/qargo/authentication/qargo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qargo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qargo/authentication/qargo-authentication.yml
  title: ''
  type: OAuthScopes
  url: authentication/qargo-authentication.yml
- group: design
  href: https://artifacts.apis.io/qargo/conventions/qargo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qargo-conventions.yml
- group: design
  href: https://artifacts.apis.io/qargo/errors/qargo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qargo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qargo/lifecycle/qargo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qargo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/qargo/lifecycle/qargo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/qargo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/qargo/changelog/qargo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qargo-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://api-docs.qargo.com/docs/section/changelog
- group: agent
  href: https://artifacts.apis.io/qargo/mcp/qargo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qargo-mcp.yml
- group: design
  href: https://artifacts.apis.io/qargo/asyncapi/qargo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/qargo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/qargo/agentic-access/qargo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qargo-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/qargo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/qargo/data-model/qargo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qargo-data-model.yml
- group: design
  href: https://artifacts.apis.io/qargo/conformance/qargo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qargo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/qargo/security/qargo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qargo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/qargo/well-known/qargo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qargo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/qargo/llms/qargo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qargo-llms.txt
- group: build
  href: https://artifacts.apis.io/qargo/postman/qargo-postman.json
  title: ''
  type: Postman
  url: postman/qargo-postman.json
- group: operate
  title: ''
  type: Support
  url: https://help.qargo.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.qargo.com/resources/news-and-blogs/
- group: start
  title: ''
  type: Login
  url: https://app.qargo.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qargo.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qargo.com/privacy-notice/
- group: other
  href: https://artifacts.apis.io/qargo/privacy/qargo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qargo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qargo/eligibility/qargo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qargo-eligibility.yml
created: '2026-07-17'
description: Qargo is an intelligent transport management platform (TMS) for road carriers, freight forwarders and 3PLs, using AI to automate operational and administrative work across planning, execution, tracking and accounting. Qargo publishes a public Qargo TMS API (OpenAPI 3.1, v1.2.0, base https://api.qargo.com) exposing tenant-level integration and operational endpoints for orders, trips, companies, resources, documents, tasks and accounting, plus inbound and outbound webhooks and separate Subcontractor and Customer APIs. Service-to-service authentication uses OAuth2 client-credentials (JWT); webhooks use HTTP Basic. Qargo is a Balderton Capital portfolio company.
finops:
- has_sources: true
  method: derived
  name: Qargo Finops
  primary_unit: ''
  service_category: ''
  slug: qargo-finops
  template: true
image: https://app.qargo.com/assets/Qargo_Icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at api-docs.qargo.com over HTTP; 6 tools listed.
  name: Qargo API documentation
  slug: qargo-api-documentation
modified: '2026-07-20'
name: Qargo
nav: Providers
network: true
overview: 'Qargo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including API / Accounting API, API / Authentication API, API / Company API, and 19 more. Tagged areas include Company, Transport Management, Logistics, Supply Chain, and Freight.


  The Qargo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Qargo''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 26 more developer resources.'
plans:
- name: Qargo Plans Pricing
  plan_count: 1
  slug: qargo-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Qargo API Rules
  rule_count: 56
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 13
  slug: qargo-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.62
  coverage:
    artifact_dirs: 34
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.3
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 64.1
    developer_ergonomics: 58.7
    discoverability: 71.7
    operational_transparency: 28.6
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qargo/qargo-2026-08-17T081412.png
security:
- kind: authentication
  name: Qargo Authentication
  slug: qargo-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Qargo Domain Security
  slug: qargo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Create and reconcile a Qargo sales invoice
  slug: qargo-create-sales-invoice
- name: Import an order into Qargo and track its status
  slug: qargo-import-order
- name: Sync master data (companies and resources) into Qargo
  slug: qargo-sync-master-data
slug: qargo
tags:
- Company
- Transport Management
- Logistics
- Supply Chain
- Freight
- TMS
- Accounting
- Webhook
website: https://www.qargo.com/
---
