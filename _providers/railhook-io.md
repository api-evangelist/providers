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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 155
  human_in_the_loop: 9
  name: Railhook Agentic Access
  operation_count: 273
  slug: railhook-io-agentic-access
  summary_line: 273 operations · 155 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Alert rules and fired alert events
  name: Railhook Alerts API
  slug: railhook-io-alerts-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: API key management for event ingestion
  name: Railhook API Keys API
  slug: railhook-io-api-keys-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: The audit-log-controller API from Railhook — 2 operation(s) for audit-log-controller.
  name: Railhook Audit Log Controller API
  slug: railhook-io-audit-log-controller-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: User registration, login, and session management
  name: Railhook Authentication API
  slug: railhook-io-authentication-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Plan catalog, usage, and subscription management
  name: Railhook Billing API
  slug: railhook-io-billing-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Failures reported by the dashboard
  name: Railhook Client Errors API
  slug: railhook-io-client-errors-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Your own users, their endpoints, and the portal sessions you open for them
  name: Railhook Consumers API
  slug: railhook-io-consumers-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Messages from the public site to the deployment's support address
  name: Railhook Contact API
  slug: railhook-io-contact-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Project dashboard, statistics and analytics
  name: Railhook Dashboard API
  slug: railhook-io-dashboard-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: DLQ management operations
  name: Railhook Dead Letter Queue API
  slug: railhook-io-dead-letter-queue-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Shareable debug links with PII-safe payloads
  name: Railhook Debug Links API
  slug: railhook-io-debug-links-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Delivery status and replay operations
  name: Railhook Deliveries API
  slug: railhook-io-deliveries-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Read-only sessions in the public demo organization
  name: Railhook Demo API
  slug: railhook-io-demo-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Device code flow for CLI authentication
  name: Railhook Device Authentication API
  slug: railhook-io-device-authentication-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Encryption key management and rotation (platform-admin operator credential only)
  name: Railhook Encryption Admin API
  slug: railhook-io-encryption-admin-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Webhook endpoint configuration
  name: Railhook Endpoints API
  slug: railhook-io-endpoints-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Replay events by time range and filters
  name: Railhook Event Time Machine API
  slug: railhook-io-event-time-machine-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Event ingestion API
  name: Railhook Events API
  slug: railhook-io-events-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Incident management with timeline and RCA
  name: Railhook Incidents API
  slug: railhook-io-incidents-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Incoming webhook forwarding destinations
  name: Railhook Incoming Destinations API
  slug: railhook-io-incoming-destinations-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Incoming webhook events monitoring
  name: Railhook Incoming Events API
  slug: railhook-io-incoming-events-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Incoming webhook source configuration
  name: Railhook Incoming Sources API
  slug: railhook-io-incoming-sources-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Public incoming webhook ingress endpoint
  name: Railhook Ingress API
  slug: railhook-io-ingress-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Connecting AI apps to a project over OAuth, for the MCP server
  name: Railhook MCP apps API
  slug: railhook-io-mcp-apps-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Operator view of every tenant, and suspension (platform admin only)
  name: Railhook Organization Admin API
  slug: railhook-io-organization-admin-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Organization member management
  name: Railhook Organizations API
  slug: railhook-io-organizations-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: PII masking rules for payload sanitization
  name: Railhook PII Masking API
  slug: railhook-io-pii-masking-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Deployment-wide overview and accounts (platform admin only)
  name: Railhook Platform Admin API
  slug: railhook-io-platform-admin-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: What the embedded customer portal calls, authenticated by a portal session
  name: Railhook Portal API
  slug: railhook-io-portal-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Project management
  name: Railhook Projects API
  slug: railhook-io-projects-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Event routing and filtering rules
  name: Railhook Rules API
  slug: railhook-io-rules-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Event type catalog and schema versioning
  name: Railhook Schema Registry API
  slug: railhook-io-schema-registry-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Event type subscriptions for endpoints
  name: Railhook Subscriptions API
  slug: railhook-io-subscriptions-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Webhook testing tool - temporary request bin endpoints
  name: Railhook Test Endpoints API
  slug: railhook-io-test-endpoints-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Preview payload transformations and dry-run deliveries
  name: Railhook Transform Preview API
  slug: railhook-io-transform-preview-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Reusable payload transformation templates
  name: Railhook Transformations API
  slug: railhook-io-transformations-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Public tunnel ingress endpoints
  name: Railhook Tunnel Ingress API
  slug: railhook-io-tunnel-ingress-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: CLI tunnel session management
  name: Railhook Tunnels API
  slug: railhook-io-tunnels-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Project usage statistics and metrics
  name: Railhook Usage API
  slug: railhook-io-usage-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Public endpoints to receive and capture webhook requests
  name: Railhook Webhook Capture API
  slug: railhook-io-webhook-capture-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Public webhook tester URLs that need no account
  name: Railhook Webhook Tester API
  slug: railhook-io-webhook-tester-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: Visual workflow automation
  name: Railhook Workflows API
  slug: railhook-io-workflows-api
artifact_total: 58
common:
- group: other
  href: https://artifacts.apis.io/railhook-io/capabilities/railhook-io-capability-edges.yml
  title: Railhook Business Capability Map
  type: CapabilityMap
  url: capabilities/railhook-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/railhook-io/agentic-access/railhook-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/railhook-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/railhook-io/rules/railhook-io-rules.yml
  title: ''
  type: Spectral
  url: rules/railhook-io-rules.yml
- group: design
  href: https://artifacts.apis.io/railhook-io/json-ld/railhook-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/railhook-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/railhook-io/vocabulary/railhook-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/railhook-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/railhook-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/railhook-io/data-model/railhook-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/railhook-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/railhook-io/cli/railhook-io-cli.yml
  title: ''
  type: CLI
  url: cli/railhook-io-cli.yml
- group: design
  href: https://artifacts.apis.io/railhook-io/conventions/railhook-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/railhook-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/railhook-io/conventions/railhook-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/railhook-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/railhook-io/authentication/railhook-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/railhook-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/railhook-io/errors/railhook-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/railhook-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/railhook-io/conformance/railhook-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/railhook-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/railhook-io/well-known/railhook-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/railhook-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/railhook-io/hosts/railhook-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/railhook-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/railhook-io/vendors/railhook-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/railhook-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://railhook.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/vadymkykalo/railhook/releases
- group: auth
  href: https://artifacts.apis.io/railhook-io/security/railhook-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/railhook-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://railhook.io/
- group: docs
  title: ''
  type: Documentation
  url: https://railhook.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://railhook.io/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://railhook.io/docs/start/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://railhook.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://railhook.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://railhook.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://railhook.io/terms
created: '2026-11-22'
description: Railhook provides an open-source webhook gateway that lets developers self‑host webhook infrastructure. It supports incoming webhooks from services like Stripe, GitHub, Shopify and outgoing webhooks to customers, offering features such as retries, signature verification, a customer portal, replay, and detailed logs. Users can run Railhook on their own servers via Docker Compose or Helm, or use the hosted cloud version with a free tier. The platform is MIT‑licensed and includes a CLI, API reference, and extensive documentation.
image: https://railhook.io/social-card.png
json_schemas:
- name: DeliveryDryRunResponse
  property_count: 15
  slug: railhook-io-delivery-dry-run-response
- name: IncomingDestinationRequest
  property_count: 11
  slug: railhook-io-incoming-destination-request
- name: IncomingSourceRequest
  property_count: 9
  slug: railhook-io-incoming-source-request
- name: TransformPreviewResponse
  property_count: 12
  slug: railhook-io-transform-preview-response
- name: TransformationResponse
  property_count: 12
  slug: railhook-io-transformation-response
- name: TransformationVersionResponse
  property_count: 10
  slug: railhook-io-transformation-version-response
jsonld:
- class_count: 120
  name: Railhook Io Context
  property_count: 312
  slug: railhook-io-context
layout: provider
modified: '2026-11-22'
name: Railhook
nav: Providers
network: true
overview: 'Railhook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Alerts API, API Keys API, Audit Log Controller API, and 39 more. Tagged areas include Company, Webhook, Open Source, and Self-Hosted.


  The Railhook catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Railhook''s developer surface includes CLI, authentication, changelog, documentation, API reference, getting-started guide, pricing, and 20 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Railhook API Rules
  rule_count: 65
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 15
  slug: railhook-io-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.73
  coverage:
    artifact_dirs: 24
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 52.9
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Railhook Authentication
  slug: railhook-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Railhook Domain Security
  slug: railhook-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: railhook-io-create-and-trigger-workflow
  slug: railhook-io-create-and-trigger-workflow
  url: https://artifacts.apis.io/railhook-io/skills/railhook-io-create-and-trigger-workflow.md
- name: railhook-io-create-and-verify-endpoint
  slug: railhook-io-create-and-verify-endpoint
  url: https://artifacts.apis.io/railhook-io/skills/railhook-io-create-and-verify-endpoint.md
- name: railhook-io-ingest-and-retrieve-event
  slug: railhook-io-ingest-and-retrieve-event
  url: https://artifacts.apis.io/railhook-io/skills/railhook-io-ingest-and-retrieve-event.md
- name: railhook-io-manage-alert-rules
  slug: railhook-io-manage-alert-rules
  url: https://artifacts.apis.io/railhook-io/skills/railhook-io-manage-alert-rules.md
- name: railhook-io-replay-deliveries
  slug: railhook-io-replay-deliveries
  url: https://artifacts.apis.io/railhook-io/skills/railhook-io-replay-deliveries.md
slug: railhook-io
tags:
- Company
- Webhook
- Open Source
- Self-Hosted
website: https://railhook.io/
---
