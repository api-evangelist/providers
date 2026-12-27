---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Payrails' REST API for payment orchestration — executions and payment actions (authorize, confirm, capture, cancel, refund, payout), instruments and tokens, the PCI vault, providers and workflow confi
  name: Payrails API
  slug: payrails-api
artifact_total: 10
asyncapis:
- description: ''
  name: Payrails Notifications Webhooks
  slug: payrails-notifications-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.payrails.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.payrails.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.payrails.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.payrails.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.payrails.com/docs/set-up-your-payrails-account-and-environment
- group: company
  title: ''
  type: Blog
  url: https://www.payrails.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.payrails.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/payrails
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.payrails.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.payrails.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.payrails.com
- group: auth
  href: https://artifacts.apis.io/payrails/authentication/payrails-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payrails-authentication.yml
- group: design
  href: https://artifacts.apis.io/payrails/conventions/payrails-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/payrails-conventions.yml
- group: design
  href: https://artifacts.apis.io/payrails/conventions/payrails-conventions.yml
  title: ''
  type: Conventions
  url: conventions/payrails-conventions.yml
- group: design
  href: https://artifacts.apis.io/payrails/errors/payrails-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payrails-problem-types.yml
- group: build
  href: https://artifacts.apis.io/payrails/errors/payrails-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/payrails-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/payrails/lifecycle/payrails-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/payrails-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.payrails.com/docs/v6-migration-guide
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.payrails.com/docs/v6-migration-guide
- group: start
  href: https://artifacts.apis.io/payrails/sandbox/payrails-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/payrails-sandbox.yml
- group: design
  href: https://artifacts.apis.io/payrails/asyncapi/payrails-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/payrails-notifications-webhooks.yml
- group: build
  href: https://artifacts.apis.io/payrails/packages/payrails-packages.yml
  title: ''
  type: Packages
  url: packages/payrails-packages.yml
- group: build
  href: https://artifacts.apis.io/payrails/packages/payrails-packages.yml
  title: ''
  type: SDKs
  url: packages/payrails-packages.yml
- group: design
  href: https://artifacts.apis.io/payrails/components/payrails-components.yml
  title: ''
  type: Components
  url: components/payrails-components.yml
- group: agent
  href: https://artifacts.apis.io/payrails/mcp/payrails-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/payrails-mcp.yml
- group: agent
  href: https://artifacts.apis.io/payrails/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/payrails/data-model/payrails-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payrails-data-model.yml
- group: design
  href: https://artifacts.apis.io/payrails/conformance/payrails-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payrails-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.payrails.com/security
- group: agent
  href: https://artifacts.apis.io/payrails/well-known/payrails-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/payrails-well-known.yml
- group: auth
  href: https://artifacts.apis.io/payrails/security/payrails-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payrails-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/payrails/security/payrails-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/payrails-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.payrails.com/security
- group: auth
  href: https://artifacts.apis.io/payrails/security/payrails-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/payrails-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/payrails/llms/payrails-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payrails-llms.txt
- group: commercial
  href: https://artifacts.apis.io/payrails/terms/payrails-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/payrails-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/payrails/privacy/payrails-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payrails-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/payrails/compliance/payrails-compliance.yml
  title: ''
  type: Attestations
  url: compliance/payrails-compliance.yml
- group: docs
  href: https://artifacts.apis.io/payrails/ai-preferences/payrails-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/payrails-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/payrails/data-license/payrails-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/payrails-data-license.yml
created: '2026-07-17'
description: Payrails is a modular payment and financial infrastructure platform — "the operating system for profitable growth" — that gives merchants unified control over payments, tokenization, and financial data. Its API and SDKs orchestrate payments across many payment service providers (Adyen, Stripe, Checkout.com, Braintree, Klarna, and 100+ local methods), with a PCI-certified token vault, network tokenization, 3D Secure, a no-code Workflow Studio for routing and decisioning, automated reconciliation, chargeback/dispute management, fraud screening, and unified analytics. Authentication is OAuth 2.0 client-credentials (plus optional mTLS); events are delivered as HMAC-signed webhooks. Used by Eneba, PUMA, Vinted, Preply, inDrive, Just Eat, and Careem.
image: https://www.payrails.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Payrails
nav: Providers
network: true
overview: 'Payrails is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Payment Orchestration, Fintech, and Tokenization.


  The Payrails catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Payrails'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, changelog, and 33 more developer resources.'
random_paper: 29
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.73
      facet: regulatory
      mean: 19.5
      score: 44.4
      weight: 0.15
    base: 50.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.7
  coverage:
    artifact_dirs: 28
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 61.9
  previous_composite: 54.7
  provenance:
    conformance: first-party
    mcp: derived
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/payrails/payrails-2026-08-07T191653.png
security:
- kind: authentication
  name: Payrails Authentication
  slug: payrails-authentication
  summary_line: oauth2/mutualTLS · 3 schemes
- kind: domain-security
  name: Payrails Domain Security
  slug: payrails-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Payrails Vulnerability Disclosure
  slug: payrails-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Payrails Trust Center
  slug: payrails-trust-center
  summary_line: PCI DSS, GDPR
skill_count: 4
skills:
- name: Accept a card payment
  slug: payrails-accept-a-card-payment
  url: https://artifacts.apis.io/payrails/skills/payrails-accept-a-card-payment.md
- name: Defend a dispute
  slug: payrails-defend-a-dispute
  url: https://artifacts.apis.io/payrails/skills/payrails-defend-a-dispute.md
- name: Refund a payment
  slug: payrails-refund-a-payment
  url: https://artifacts.apis.io/payrails/skills/payrails-refund-a-payment.md
- name: Tokenize and vault a card
  slug: payrails-tokenize-a-card
  url: https://artifacts.apis.io/payrails/skills/payrails-tokenize-a-card.md
slug: payrails
tags:
- Company
- Payments
- Payment Orchestration
- Fintech
- Tokenization
- Fraud Prevention
- Disputes
- Reconciliation
- Checkout
- Financial Infrastructure
website: https://www.payrails.com/
---
