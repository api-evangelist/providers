---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - '{''url'': ''https://humanapi.co/'', ''status'': 301, ''note'': ''declared website redirects to https://risk.lexisnexis.com/products/health-intelligence-ehr — a different registrable domain (humanapi.co -> lexisnexis.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Human API Agentic Access
  operation_count: 15
  slug: human-api-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 15
apis:
- description: The consumer-mediated Data API (legacy v2.1) for querying a user's normalized health data - wellness data from wearable devices and apps, and medical data (records, labs, medications, encounters) from
  name: Human API Data API
  slug: human-api-data-api
- baseURL: https://auth.humanapi.co
  baseurl_source: contract
  description: API endpoints to authorize a client app for the Admin API
  name: Human API Admin API
  phrasing_intents:
  - id: postV1AdminToken
    intent: Create an admin API client token
    question: How do I get an admin token for my client?
  phrasing_ops: 1
  slug: human-api-admin-api
- baseURL: https://auth.humanapi.co
  baseurl_source: contract
  description: API endpoints to generate tokens for Connect App
  name: Human API Connect API
  phrasing_intents:
  - id: postV1ConnectToken
    intent: Generate a connect token for a user
    question: How do I get a connect token for a user from an external auth system?
  phrasing_ops: 1
  slug: human-api-connect-api
- baseURL: https://admin.humanapi.co
  baseurl_source: declared
  description: API endpoints to get orders
  name: Human API Orders API
  phrasing_intents:
  - id: getOrderTypes
    intent: List order types
    question: What order types can I create?
  phrasing_ops: 1
  slug: human-api-orders-api
- baseURL: https://admin.humanapi.co
  baseurl_source: declared
  description: API endpoints to manage user resports
  name: Human API Reports API
  phrasing_intents:
  - id: getReportById
    intent: Get a user report by ID
    question: How do I fetch the content of one user report?
  - id: getUserReports
    intent: List a user's reports
    question: Which reports are available to a user?
  phrasing_ops: 2
  slug: human-api-reports-api
- baseURL: https://admin.humanapi.co
  baseurl_source: declared
  description: API endpoints to request different resources
  name: Human API Resources API
  phrasing_intents:
  - id: getTasksLiistLink
    intent: Get a link to a consumer's tasks
    question: How do I get a link to see the tasks for a consumer's order?
  phrasing_ops: 1
  slug: human-api-resources-api
- baseURL: https://admin.humanapi.co
  baseurl_source: declared
  description: API endpoints to manage subscriptions
  name: Human API Subscriptions API
  phrasing_intents:
  - id: createSubscription
    intent: Create a subscription
    question: How do I sign a user up for a subscription?
  - id: getUsersSubscriptions
    intent: Find a user's subscription
    question: Which subscription is a given user signed up for?
  - id: deleteSubscription
    intent: Delete a subscription
    question: How do I cancel a user's subscription?
  - id: getSubscriptionDetails
    intent: Get a subscription's details
    question: What are the details of a specific subscription?
  phrasing_ops: 4
  slug: human-api-subscriptions-api
- baseURL: https://admin.humanapi.co
  baseurl_source: declared
  description: API endpoints to manage users
  name: Human API Users API
  phrasing_intents:
  - id: performActionForUser
    intent: Perform an action for a user
    question: How do I trigger an action for a specific user?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to the system?
  - id: getUsersList
    intent: List active users
    question: Which users are currently active?
  - id: getUserDetails
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: userProviders
    intent: List a user's providers
    question: Which providers are linked to a user?
  phrasing_ops: 5
  slug: human-api-users-api
artifact_total: 25
asyncapis:
- description: Webhook notifications the Health Intelligence Platform pushes to a configured client endpoint. Notifications are delivered as JSON arrays of event objects. Enablement is per-client and arranged with a
  name: Human API HIP Notifications
  slug: human-api-notifications-asyncapi
collections:
- collection_type: open
  name: Admin API
  slug: open-human-api-admin-order-types
- collection_type: open
  name: Admin API
  slug: open-human-api-admin-user-reports
- collection_type: open
  name: Admin API
  slug: open-human-api-admin-users-list
- collection_type: open
  name: HAPI Auth Public
  slug: open-human-api-auth-admin-token
- collection_type: open
  name: HAPI Auth Public
  slug: open-human-api-auth-connect-token
common:
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/lexisnexis-risk-solutions/
- group: agent
  href: https://artifacts.apis.io/human-api/agentic-access/human-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/human-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/human-api/security/human-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/human-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/human-api/authentication/human-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/human-api-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://humanapi.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.humanapi.co/
- group: docs
  title: ''
  type: Documentation
  url: https://reference.humanapi.co/
- group: docs
  title: ''
  type: APIReference
  url: https://reference.humanapi.co/docs/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://reference.humanapi.co/docs/integration-best-practices
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/humanapi
- group: operate
  title: ''
  type: StatusPage
  url: https://status.humanapi.co/
- group: start
  title: ''
  type: Login
  url: https://developer.humanapi.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.humanapi.co/developer-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humanapi.co/privacy-policy
- group: build
  href: https://artifacts.apis.io/human-api/packages/human-api-packages.yml
  title: ''
  type: Packages
  url: packages/human-api-packages.yml
- group: build
  href: https://artifacts.apis.io/human-api/packages/human-api-packages.yml
  title: ''
  type: SDKs
  url: packages/human-api-packages.yml
- group: build
  href: https://artifacts.apis.io/human-api/cli/human-api-cli.yml
  title: ''
  type: CLI
  url: cli/human-api-cli.yml
- group: design
  href: https://artifacts.apis.io/human-api/components/human-api-components.yml
  title: ''
  type: Components
  url: components/human-api-components.yml
- group: agent
  href: https://artifacts.apis.io/human-api/llms/human-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/human-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/human-api/mcp/human-api-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/human-api-mcp.yml
- group: build
  href: https://artifacts.apis.io/human-api/mcp/human-api-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/human-api-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/human-api/conventions/human-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/human-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/human-api/errors/human-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/human-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/human-api/lifecycle/human-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/human-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/human-api/data-model/human-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/human-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/human-api/conformance/human-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/human-api-conformance.yml
- group: docs
  href: https://artifacts.apis.io/human-api/asyncapi/human-api-notifications-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/human-api-notifications-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/human-api/asyncapi/human-api-notifications-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/human-api-notifications-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/human-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/human-api/overlays/human-api-admin-order-types-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/human-api-admin-order-types-overlay.yaml
- group: other
  href: https://artifacts.apis.io/human-api/overlays/human-api-admin-user-reports-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/human-api-admin-user-reports-overlay.yaml
- group: other
  href: https://artifacts.apis.io/human-api/overlays/human-api-admin-users-list-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/human-api-admin-users-list-overlay.yaml
- group: other
  href: https://artifacts.apis.io/human-api/overlays/human-api-auth-admin-token-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/human-api-auth-admin-token-overlay.yaml
- group: other
  href: https://artifacts.apis.io/human-api/overlays/human-api-auth-connect-token-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/human-api-auth-connect-token-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/human-api/plans/human-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/human-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/human-api/rate-limits/human-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/human-api-rate-limits.yml
- group: auth
  title: ''
  type: Compliance
  url: https://reference.humanapi.co/page/epic-documentation
- group: operate
  title: ''
  type: Support
  url: https://support.humanapi.co/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.humanapi.co/hc/en-us
- group: other
  href: https://artifacts.apis.io/human-api/overlays/human-api-admin-user-create-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/human-api-admin-user-create-overlay.yaml
- group: other
  href: https://artifacts.apis.io/human-api/overlays/human-api-admin-user-details-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/human-api-admin-user-details-overlay.yaml
- group: other
  href: https://artifacts.apis.io/human-api/overlays/human-api-admin-user-actions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/human-api-admin-user-actions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/human-api/overlays/human-api-admin-user-providers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/human-api-admin-user-providers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/human-api/overlays/human-api-admin-subscriptions-list-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/human-api-admin-subscriptions-list-overlay.yaml
- group: other
  href: https://artifacts.apis.io/human-api/overlays/human-api-admin-subscription-create-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/human-api-admin-subscription-create-overlay.yaml
- group: other
  href: https://artifacts.apis.io/human-api/overlays/human-api-admin-subscription-details-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/human-api-admin-subscription-details-overlay.yaml
- group: other
  href: https://artifacts.apis.io/human-api/overlays/human-api-admin-subscription-delete-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/human-api-admin-subscription-delete-overlay.yaml
- group: other
  href: https://artifacts.apis.io/human-api/overlays/human-api-admin-report-by-id-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/human-api-admin-report-by-id-overlay.yaml
- group: other
  href: https://artifacts.apis.io/human-api/overlays/human-api-admin-consumer-link-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/human-api-admin-consumer-link-overlay.yaml
- group: other
  href: https://artifacts.apis.io/human-api/privacy/human-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/human-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/human-api/compliance/human-api-compliance.yml
  title: ''
  type: Attestations
  url: compliance/human-api-compliance.yml
created: '2026-07-24'
description: Human API is a United States health data platform, founded in 2013 and now part of LexisNexis Risk Solutions, that aggregates, normalizes, and delivers digital and clinical health data from providers, hospitals, labs, pharmacies, wearables, and apps through a single API. Its consumer-mediated Data API returns normalized wellness and medical records via user access tokens (Human Connect single sign-on), while its Health Intelligence Platform (HIP) Admin API lets enterprises order electronic health record (EHR) retrievals, manage users and subscriptions, and receive condensed clinical summary reports - primarily to accelerate life insurance underwriting by reaching 30,000+ data sources across roughly 270 million lives. The surface is a proprietary REST/JSON API secured with OAuth2-style client credentials and Bearer JWT tokens; it is not a HL7 FHIR or SMART-on-FHIR API. Access is gated behind a developer portal and partner agreement.
finops:
- has_sources: true
  method: derived
  name: Human API Finops
  primary_unit: ''
  service_category: ''
  slug: human-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-08-15'
name: Human API
nav: Providers
network: true
overview: 'Human API publishes 15 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Admin API, Connect API, Orders API, and 5 more. Tagged areas include Healthcare, United States, Health Data, Electronic Health Records, and Interoperability.


  The Human API catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Human API''s developer surface includes authentication, documentation, API reference, getting-started guide, CLI, support, and 45 more developer resources.'
plans:
- name: Human API Plans Pricing
  plan_count: 0
  slug: human-api-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Human API Rate Limits
  slug: human-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Human API API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: human-api-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 12.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.92
  coverage:
    artifact_dirs: 36
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 39.4
    contract_governance: 31.8
    contract_quality: 57.5
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/human-api/human-api-2026-07-25T221654.png
security:
- kind: authentication
  name: Human API Authentication
  slug: human-api-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Human API Domain Security
  slug: human-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Connect a user and read their normalized health data
  slug: human-api-connect-user-and-read-health-data
  url: https://artifacts.apis.io/human-api/skills/human-api-connect-user-and-read-health-data.md
- name: Subscribe case managers to Human API case notifications
  slug: human-api-manage-case-notification-subscriptions
  url: https://artifacts.apis.io/human-api/skills/human-api-manage-case-notification-subscriptions.md
- name: Order an EHR retrieval and fetch the clinical report
  slug: human-api-order-ehr-and-fetch-reports
  url: https://artifacts.apis.io/human-api/skills/human-api-order-ehr-and-fetch-reports.md
- name: Submit an EHR order and track it to a terminal state
  slug: human-api-submit-and-track-an-ehr-order
  url: https://artifacts.apis.io/human-api/skills/human-api-submit-and-track-an-ehr-order.md
slug: human-api
tags:
- Healthcare
- United States
- Health Data
- Electronic Health Records
- Interoperability
- Remote Monitoring
- Wearables
- Life Insurance
- Clinical Data
- Health API
website: https://humanapi.co/
---
