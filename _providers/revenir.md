---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Partner API that lets banks and card providers integrate Revenir's VAT reclaim service natively into their banking apps, with real-time data processing and customisable features. The reference is publ
  name: Revenir Open API
  slug: revenir-open-api
artifact_total: 6
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.revenir.ai/data-security-compliance/
- group: auth
  href: https://artifacts.apis.io/revenir/security/revenir-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/revenir-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/revenir/authentication/revenir-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revenir-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.revenir.ai/
- group: design
  href: https://artifacts.apis.io/revenir/lifecycle/revenir-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/revenir-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/revenir/conformance/revenir-conformance.yml
  title: ''
  type: Conformance
  url: conformance/revenir-conformance.yml
- group: other
  href: https://artifacts.apis.io/revenir/hosts/revenir-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/revenir-hosts.yml
- group: build
  href: https://artifacts.apis.io/revenir/integrations/revenir-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/revenir-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/revenir/vendors/revenir-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/revenir-vendors.yml
- group: auth
  href: https://artifacts.apis.io/revenir/security/revenir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revenir-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.revenir.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.revenir.ai/docs/revenir-open-api-docs/
- group: start
  title: ''
  type: Login
  url: https://www.revenir.ai/account/
- group: start
  title: ''
  type: SignUp
  url: https://www.revenir.ai/sign-up/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revenir.ai/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.revenir.ai/press/
- group: operate
  title: ''
  type: Contact
  url: https://www.revenir.ai/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/revenir/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.revenir.ai/privacy-policy/
coverage:
  checked: '2026-12-23'
  detail: Revenir's Swagger-UI 'Revenir Open API Docs' page at www.revenir.ai/docs/revenir-open-api-docs/ answers 200 but shows only 'You need to be logged in to view this content', and the spec is loaded only for logged-in bank partners, so no contract, base URL or rate limits are public.
  evidence:
  - status: 200
    url: https://www.revenir.ai/docs/revenir-open-api-docs/
  - status: 404
    url: https://www.revenir.ai/llms.txt
  - status: 200
    url: https://www.revenir.ai/revenir-for-banks/
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: Revenir is a London-based, Y Combinator-backed fintech that automates VAT reclaim (tax-free shopping refunds) for travellers through white-label partnerships with banks and card providers. Cardholders upload a photo of an eligible VAT receipt in their banking app, Revenir uses AI to automate the reclaim forms, and the refund is paid back to the customer's account. Banks can offer the service through a dedicated web app embedded in their banking app or through a fully native API integration documented in a partner-only Open API reference.
image: https://www.revenir.ai/wp-content/uploads/2024/11/Socials-Image.jpg
layout: provider
modified: '2026-12-23'
name: Revenir
nav: Providers
network: true
overview: 'Revenir is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, VAT Refunds, Tax, and Banking.


  Revenir''s developer surface includes authentication, documentation, signup flow, and 16 more developer resources.'
plans:
- name: Revenir Plans Pricing
  plan_count: 0
  slug: revenir-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Revenir Rate Limits
  slug: revenir-rate-limits
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 20.4
      score: 18.9
      weight: 0.15
    base: 20.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.27
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 58.9
    operational_transparency: 14.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Revenir Authentication
  slug: revenir-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Revenir Domain Security
  slug: revenir-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Revenir Trust Center
  slug: revenir-trust-center
  summary_line: ISO/IEC 27001
slug: revenir
tags:
- Company
- Fintech
- VAT Refunds
- Tax
- Banking
- Payments
- Travel
website: https://www.revenir.ai/
---
