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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.y.uno
  baseurl_source: declared
  description: Core Yuno Payments API — customers, checkout sessions, payments, refunds, captures, subscriptions, payouts, disputes, reports, banking connectivity and PCI Proxy. Header API-key auth with X-Idempotenc
  name: Yuno Payments API
  slug: yuno-payments-api
artifact_total: 9
asyncapis:
- description: ''
  name: Yuno Webhooks
  slug: yuno-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/yuno/security/yuno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yuno-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://y.uno
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.y.uno/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.y.uno/docs/your-payment-operative-system
- group: docs
  title: ''
  type: APIReference
  url: https://docs.y.uno/reference/getting-started/api-reference-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.y.uno/reference/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.y.uno
- group: company
  title: ''
  type: Blog
  url: https://y.uno/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yuno-payments
- group: operate
  title: ''
  type: StatusPage
  url: https://status.y.uno
- group: commercial
  title: ''
  type: TermsOfService
  url: https://y.uno/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://y.uno/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.y.uno/
- group: auth
  title: ''
  type: Compliance
  url: https://security.y.uno/
- group: auth
  title: ''
  type: Security
  url: https://security.y.uno/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.y.uno/changelog
- group: docs
  href: https://artifacts.apis.io/yuno/openapi/_original/yuno-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/yuno-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/yuno/llms/yuno-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yuno-llms.txt
- group: build
  href: https://artifacts.apis.io/yuno/packages/yuno-packages.yml
  title: ''
  type: Packages
  url: packages/yuno-packages.yml
- group: build
  href: https://artifacts.apis.io/yuno/packages/yuno-packages.yml
  title: ''
  type: SDKs
  url: packages/yuno-packages.yml
- group: agent
  href: https://artifacts.apis.io/yuno/mcp/yuno-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yuno-mcp.yml
- group: auth
  href: https://artifacts.apis.io/yuno/authentication/yuno-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yuno-authentication.yml
- group: design
  href: https://artifacts.apis.io/yuno/conventions/yuno-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yuno-conventions.yml
- group: design
  href: https://artifacts.apis.io/yuno/conventions/yuno-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/yuno-conventions.yml
- group: design
  href: https://artifacts.apis.io/yuno/errors/yuno-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yuno-problem-types.yml
- group: build
  href: https://artifacts.apis.io/yuno/errors/yuno-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/yuno-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/yuno/lifecycle/yuno-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yuno-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/yuno/sandbox/yuno-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/yuno-sandbox.yml
- group: design
  href: https://artifacts.apis.io/yuno/conformance/yuno-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yuno-conformance.yml
- group: auth
  href: https://artifacts.apis.io/yuno/security/yuno-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yuno-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/yuno/components/yuno-components.yml
  title: ''
  type: Components
  url: components/yuno-components.yml
- group: design
  href: https://artifacts.apis.io/yuno/data-model/yuno-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yuno-data-model.yml
- group: design
  href: https://artifacts.apis.io/yuno/asyncapi/yuno-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/yuno-webhooks.yml
- group: other
  href: https://artifacts.apis.io/yuno/overlays/yuno-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/yuno-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/yuno/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/yuno/changelog/yuno-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/yuno-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/yuno/terms/yuno-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yuno-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yuno/privacy/yuno-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yuno-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yuno/eligibility/yuno-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yuno-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/yuno/ai-preferences/yuno-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/yuno-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/yuno/data-license/yuno-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yuno-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/yuno-payments/yuno-ai
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://y.uno/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Yuno is a global payment orchestration platform that lets merchants connect to 1,000+ payment methods, PSPs, anti-fraud, and payout providers through a single API and SDK. Its unified checkout, smart routing, and no-code workflows consolidate a company's payment stack, reduce processing fees, and improve approval rates across markets. Yuno exposes payments, checkout sessions, customers, subscriptions, payouts, disputes, reports, banking connectivity, and a PCI Proxy, plus Web/iOS/Android/React Native/Flutter checkout SDKs, an official MCP server, and an agent toolkit for building agentic payment flows. Yuno is certified to PCI DSS v4.0, SOC 2 Type 2, ISO/IEC 27001, ISO/IEC 27701, GDPR, and is a recognized Visa Service Provider.
image: https://y.uno/favicon.ico
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 6 tools listed.
  name: Yuno MCP Server
  slug: yuno-mcp
modified: '2026-07-21'
name: Yuno
nav: Providers
network: true
overview: 'Yuno publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Payments API. Tagged areas include Company, Payments, Payment Orchestration, Fintech, and Checkout.


  The Yuno catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Yuno''s developer surface includes documentation, API reference, getting-started guide, signup flow, engineering blog, changelog, authentication, and 36 more developer resources.'
random_paper: 19
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.73
      facet: regulatory
      mean: 19.5
      score: 44.4
      weight: 0.15
    base: 47.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.66
  coverage:
    artifact_dirs: 34
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 66.9
    discoverability: 71.7
    operational_transparency: 50.0
  previous_composite: 51.7
  provenance:
    conformance: first-party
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
    score: 44.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/yuno/yuno-2026-08-17T083027.png
security:
- kind: authentication
  name: Yuno Authentication
  slug: yuno-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Yuno Domain Security
  slug: yuno-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Yuno Vulnerability Disclosure
  slug: yuno-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Yuno Trust Center
  slug: yuno-trust-center
  summary_line: GDPR, ISO/IEC 27001, ISO/IEC 27701, PCI DSS, SOC 2 Type 2, Visa Service Provider
skill_count: 2
skills:
- name: Accept a payment with Yuno
  slug: yuno-accept-a-payment
  url: https://artifacts.apis.io/yuno/skills/yuno-accept-a-payment.md
- name: Retrieve and reconcile a payment
  slug: yuno-reconcile-a-payment
  url: https://artifacts.apis.io/yuno/skills/yuno-reconcile-a-payment.md
slug: yuno
tags:
- Company
- Payments
- Payment Orchestration
- Fintech
- Checkout
- Payouts
- Subscription
website: https://y.uno
---
