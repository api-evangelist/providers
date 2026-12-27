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
    agentic_access: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 50.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The ESS Pod Storage Service implements the Solid Protocol over HTTP — LDP-style container and resource CRUD in RDF (Turtle, JSON-LD) and binary form, with Access Control Policy (ACP) resources, canoni
  name: Inrupt Pod Storage API (Solid Protocol)
  slug: pod-storage
- description: Inrupt's hosted Solid-OIDC identity provider for PodSpaces WebIDs. It publishes a standard OpenID Connect discovery document at /.well-known/openid-configuration advertising authorization, token, user
  name: Inrupt Solid OpenID Provider
  slug: solid-oidc
- description: The ESS Access Grant Service issues, queries, verifies, derives and status-checks W3C Verifiable Credentials that carry Access Requests and Access Grants — the consent receipts that authorize one agen
  name: Inrupt Access Grant Service (VC API)
  slug: access-grant
- description: 'Added in ESS 3.0, the MCP Resource Service exposes four Model Context Protocol tools — requestAccess, checkAccessRequestStatus, hasMatchingAccessGrant and getResource — over streamable HTTP, so an AI '
  name: Inrupt ESS MCP Resource Service
  slug: mcp-resource
- description: 'The Platform Management service hosts the ESS Admin API used to provision users before they first log in — creating a provisioning account, attaching a WebID and a storage container, setting identity '
  name: Inrupt ESS Platform Management API
  slug: platform-management
- baseURL: https://notification.inrupt.com
  baseurl_source: declared
  description: WebSocket Discovery
  name: Inrupt Discovery API
  phrasing_intents:
  - id: negotiate
    intent: Negotiate a notification protocol
    question: How do I find a notification protocol both sides agree on?
  phrasing_ops: 1
  slug: inrupt-discovery-api
- baseURL: https://notification.inrupt.com
  baseurl_source: declared
  conformant_ops: 1
  description: Public JSON Web Keys
  name: Inrupt Jsonkeys API
  phrasing_intents:
  - id: getJsonWebKeySet
    intent: Get the server's JSON Web Key Set
    question: Where do I get the public keys to verify signed tokens from this server?
  phrasing_ops: 1
  slug: inrupt-jsonkeys-api
- baseURL: https://notification.inrupt.com
  baseurl_source: declared
  description: Subscription Management
  name: Inrupt Subscription API
  phrasing_intents:
  - id: listSubscriptions
    intent: List my change notification subscriptions
    question: Which change notification subscriptions have I created?
  - id: createSubscription
    intent: Create a change notification subscription
    question: How do I subscribe to change notifications for my pod?
  - id: removeSubscription
    intent: Delete one of my subscriptions
    question: How do I stop receiving change notifications by removing a subscription?
  - id: fetchSubscription
    intent: Get one of my subscriptions
    question: What is the status and dispatch of a subscription I already made?
  - id: listDeliveryFailures
    intent: List failed deliveries for a subscription
    question: Which change notifications failed to reach my subscription?
  - id: listSystemSubscriptions
    intent: List system change notification subscriptions
    question: Which system-level change notification subscriptions exist?
  - id: createSystemSubscription
    intent: Create a system change notification subscription
    question: How do I create a system subscription for change notifications?
  - id: removeSystemSubscription
    intent: Delete one system subscription
    question: How do I remove a system subscription?
  phrasing_ops: 12
  slug: inrupt-subscription-api
artifact_total: 21
asyncapis:
- description: ''
  name: Inrupt Notifications Webhooks
  slug: inrupt-notifications-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.inrupt.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.inrupt.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.inrupt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.inrupt.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.inrupt.com/ess/services/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.inrupt.com/sdk/javascript-sdk/tutorial/
- group: operate
  title: ''
  type: Support
  url: https://inrupt.atlassian.net/servicedesk
- group: company
  title: ''
  type: Blog
  url: https://www.inrupt.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inrupt
- group: start
  title: ''
  type: SignUp
  url: https://start.inrupt.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inrupt.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inrupt.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.inrupt.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://www.inrupt.com/maintenance-policy
- group: auth
  title: ''
  type: Security
  url: https://www.inrupt.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.inrupt.com/trust
- group: auth
  href: https://artifacts.apis.io/inrupt/conformance/inrupt-conformance.yml
  title: ''
  type: Compliance
  url: conformance/inrupt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inrupt/llms/inrupt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inrupt-llms.txt
- group: build
  href: https://artifacts.apis.io/inrupt/packages/inrupt-packages.yml
  title: ''
  type: Packages
  url: packages/inrupt-packages.yml
- group: build
  href: https://artifacts.apis.io/inrupt/packages/inrupt-packages.yml
  title: ''
  type: SDKs
  url: packages/inrupt-packages.yml
- group: agent
  href: https://artifacts.apis.io/inrupt/well-known/inrupt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inrupt-well-known.yml
- group: agent
  href: https://artifacts.apis.io/inrupt/mcp/inrupt-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/inrupt-mcp.yml
- group: build
  href: https://artifacts.apis.io/inrupt/mcp/inrupt-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/inrupt-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/inrupt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/inrupt/conformance/inrupt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inrupt-conformance.yml
- group: design
  href: https://artifacts.apis.io/inrupt/errors/inrupt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inrupt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inrupt/lifecycle/inrupt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/inrupt-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/inrupt/changelog/inrupt-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inrupt-changelog.yml
- group: auth
  href: https://artifacts.apis.io/inrupt/scopes/inrupt-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/inrupt-scopes.yml
- group: auth
  href: https://artifacts.apis.io/inrupt/authentication/inrupt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inrupt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/inrupt/security/inrupt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inrupt-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/inrupt/security/inrupt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inrupt-vulnerability-disclosure.yml
- group: start
  href: https://artifacts.apis.io/inrupt/sandbox/inrupt-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/inrupt-sandbox.yml
- group: design
  href: https://artifacts.apis.io/inrupt/conventions/inrupt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inrupt-conventions.yml
- group: design
  href: https://artifacts.apis.io/inrupt/data-model/inrupt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inrupt-data-model.yml
- group: design
  href: https://artifacts.apis.io/inrupt/asyncapi/inrupt-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/inrupt-notifications-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/inrupt/plans/inrupt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inrupt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/inrupt/rate-limits/inrupt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inrupt-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/inrupt/overlays/inrupt-notification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/inrupt-notification-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/inrupt/terms/inrupt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inrupt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inrupt/privacy/inrupt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inrupt-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/inrupt/deprecation/inrupt-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/inrupt-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/inrupt/eligibility/inrupt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inrupt-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/inrupt/data-license/inrupt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/inrupt-data-license.yml
created: '2026-08-23'
description: Inrupt is the enterprise company founded by Sir Tim Berners-Lee and John Bruce to commercialize Solid, the open decentralized-data specification he created at MIT. Its flagship product is the Enterprise Solid Server (ESS), a Kubernetes-deployed platform of cooperating services that gives each person or organization a Pod — a personal data store with fine-grained access control, auditing, and W3C Verifiable-Credential-based Access Requests and Grants. ESS ships an Access Grant service, an Authorization service using Access Control Policies (ACP), a Pod Storage service implementing the Solid Protocol, a Notification Delivery service that pushes signed webhooks to remote HTTPS endpoints, a Platform Management service with a token-exchange and admin provisioning API, an optional hybrid keyword-plus-semantic Search service, and — since ESS 3.0 — an MCP Resource Service exposing consent-mediated tools to AI agents. Inrupt also runs PodSpaces, a hosted developer-preview deployment
  of ESS, and publishes first-party JavaScript and Java client SDKs.
finops:
- has_sources: true
  method: derived
  name: Inrupt Finops
  primary_unit: ''
  service_category: ''
  slug: inrupt-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Inrupt ships a first-party MCP server as an ESS service. The MCP Resource Service exposes four tools that let an AI agent ask a person for consent to their Pod data, watch for the approval, verify the
  name: Inrupt ESS MCP Resource Service
  slug: inrupt-ess-mcp-resource-service
modified: '2026-10-06'
name: Inrupt
nav: Providers
network: true
overview: 'Inrupt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Discovery API, Jsonkeys API, Subscription API, and 5 more. Tagged areas include Company, Solid, Personal Data Stores, Decentralized Identity, and Privacy.


  The Inrupt catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Inrupt''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 37 more developer resources.'
plans:
- name: Inrupt Plans Pricing
  plan_count: 0
  slug: inrupt-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Inrupt Rate Limits
  slug: inrupt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Inrupt API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 5
    warn: 1
  slug: inrupt-rules
scopes:
- name: Inrupt Scopes
  scope_count: 3
  slug: inrupt-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.69
      facet: regulatory
      mean: 19.5
      score: 44.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.11
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 59.1
    developer_ergonomics: 71.5
    discoverability: 68.3
    operational_transparency: 90.5
  previous_composite: 65.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 44.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/inrupt/inrupt-2026-09-02T145900.png
security:
- kind: authentication
  name: Inrupt Authentication
  slug: inrupt-authentication
  summary_line: openIdConnect/oauth2/http/mutualTLS · 7 schemes
- kind: domain-security
  name: Inrupt Domain Security
  slug: inrupt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Inrupt Vulnerability Disclosure
  slug: inrupt-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Inrupt Trust Center
  slug: inrupt-trust-center
  summary_line: ISO/IEC 27001:2022
skill_count: 2
skills:
- name: inrupt-agent-request-consent
  slug: inrupt-agent-request-consent
  url: https://artifacts.apis.io/inrupt/skills/inrupt-agent-request-consent.md
- name: inrupt-subscribe-to-pod-events
  slug: inrupt-subscribe-to-pod-events
  url: https://artifacts.apis.io/inrupt/skills/inrupt-subscribe-to-pod-events.md
slug: inrupt
tags:
- Company
- Solid
- Personal Data Stores
- Decentralized Identity
- Privacy
- Access Control
- Verifiable Credentials
- Linked Data
- RDF
- Consent Management
- Data Wallets
- Agent Infrastructure
- MCP
- Enterprise Software
website: https://www.inrupt.com/
---
