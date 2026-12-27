---
access_model:
  confidence: high
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - sandbox
  - docs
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Creates payment sessions for hosted checkout, embedded checkout and server-to-server integrations, using one POST /v1/payment-sessions schema across the three modes. Outcomes are confirmed by a signed
  name: Cropay Payment API
  slug: cropay-com-api
artifact_total: 8
asyncapis:
- description: ''
  name: Cropay Com Webhooks
  slug: cropay-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/cropay-com/plans/cropay-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cropay-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cropay-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cropay-com/asyncapi/cropay-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cropay-com-webhooks.yml
- group: start
  href: https://artifacts.apis.io/cropay-com/sandbox/cropay-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cropay-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/cropay-com/authentication/cropay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cropay-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/cropay-com/lifecycle/cropay-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cropay-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cropay-com/conformance/cropay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cropay-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cropay-com/llms/cropay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cropay-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/cropay-com/security/cropay-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cropay-com-trust-center.yml
- group: design
  href: https://artifacts.apis.io/cropay-com/conventions/cropay-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cropay-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/cropay-com/conventions/cropay-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cropay-com-conventions.yml
- group: other
  href: https://artifacts.apis.io/cropay-com/hosts/cropay-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cropay-com-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://cropay.com/en/trust/security-compliance/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cropay
- group: auth
  href: https://artifacts.apis.io/cropay-com/security/cropay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cropay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cropay.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://cropay.com/en/developers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cropay.com/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cropay.com/en/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cropay.com/en/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://cropay.com/en/guides/dating-payment-integration/
- group: start
  title: ''
  type: SignUp
  url: https://cropay.com/en/merchant-application/
- group: commercial
  title: ''
  type: Pricing
  url: https://cropay.com/en/merchant-application/
- group: operate
  title: ''
  type: Support
  url: https://cropay.com/en/cardholder-support/
- group: operate
  title: ''
  type: Contact
  url: https://cropay.com/en/contact/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cropay.com/en/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://cropay.com/en/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://cropay.com/en/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://cropay.com/en/data-processing/
- group: docs
  title: Industry Guides
  type: Documentation
  url: https://cropay.com/en/guides/
created: '2026-11-26'
description: Cropay is an international card acquiring and payment gateway brand operated by the Hong Kong company DAYCHECKOUT NETWORK TECHNOLOGY CO., LIMITED, focused on dating, live streaming, short-drama and digital content platforms. Merchants integrate through hosted checkout, embedded checkout or a server API, with 3D Secure 2, idempotency keys, signed payment notifications, and separate sandbox and production credentials. Visa and Mastercard are available after merchant underwriting, JCB needs a separate approval that is not guaranteed, and American Express is not supported. The full integration guide and sandbox credentials are provided after business review.
image: https://cropay.com/og.png
layout: provider
modified: '2026-12-25'
name: Cropay
nav: Providers
network: true
overview: 'Cropay is listed with 1 API on the [APIs.io](https://apis.io/) network: Payment API. Tagged areas include Company, Payments, Fintech, International, and Card Acquiring.


  The Cropay catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Cropay''s developer surface includes sandbox, authentication, documentation, getting-started guide, signup flow, pricing, support, and 23 more developer resources.'
plans:
- name: Cropay Plans Pricing
  plan_count: 1
  slug: cropay-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Cropay Rate Limits
  slug: cropay-com-rate-limits
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 19.5
      score: 35.9
      weight: 0.15
    base: 37.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.08
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 27.6
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 18.0
    developer_ergonomics: 55.2
    discoverability: 64.3
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cropay Authentication
  slug: cropay-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cropay Domain Security
  slug: cropay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cropay Trust Center
  slug: cropay-com-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: confirm-cropay-payment
  slug: cropay-com-confirm-payment
  url: https://artifacts.apis.io/cropay-com/skills/cropay-com-confirm-payment.md
slug: cropay-com
tags:
- Company
- Payments
- Fintech
- International
- Card Acquiring
- Payment Gateway
- 3D Secure
website: https://cropay.com/en/
---
