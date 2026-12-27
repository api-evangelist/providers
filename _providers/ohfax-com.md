---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Oh Fax Agentic Access
  operation_count: 17
  slug: ohfax-com-agentic-access
  summary_line: 17 operations · 7 acting
api_count: 1
apis:
- baseURL: https://app.ohfax.com
  baseurl_source: declared
  description: The Auth API from Oh Fax — 3 operation(s) for auth.
  name: Oh Fax Auth API
  slug: ohfax-com-auth-api
- baseURL: https://app.ohfax.com
  baseurl_source: declared
  description: The Balance API from Oh Fax — 1 operation(s) for balance.
  name: Oh Fax Balance API
  slug: ohfax-com-balance-api
- baseURL: https://app.ohfax.com
  baseurl_source: declared
  description: The Checkout API from Oh Fax — 2 operation(s) for checkout.
  name: Oh Fax Checkout API
  slug: ohfax-com-checkout-api
- baseURL: https://app.ohfax.com
  baseurl_source: declared
  description: The Dev API from Oh Fax — 3 operation(s) for dev.
  name: Oh Fax Dev API
  slug: ohfax-com-dev-api
- baseURL: https://app.ohfax.com
  baseurl_source: declared
  description: The Faxes API from Oh Fax — 4 operation(s) for faxes.
  name: Oh Fax Faxes API
  slug: ohfax-com-faxes-api
- baseURL: https://app.ohfax.com
  baseurl_source: declared
  description: The Health API from Oh Fax — 1 operation(s) for health.
  name: Oh Fax Health API
  slug: ohfax-com-health-api
- baseURL: https://app.ohfax.com
  baseurl_source: declared
  description: The Pay API from Oh Fax — 1 operation(s) for pay.
  name: Oh Fax Pay API
  slug: ohfax-com-pay-api
- baseURL: https://app.ohfax.com
  baseurl_source: declared
  description: The Quotes API from Oh Fax — 1 operation(s) for quotes.
  name: Oh Fax Quotes API
  slug: ohfax-com-quotes-api
artifact_total: 15
asyncapis:
- description: ''
  name: Ohfax Com Webhooks
  slug: ohfax-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ohfax-com/capabilities/ohfax-com-capability-edges.yml
  title: Oh Fax Business Capability Map
  type: CapabilityMap
  url: capabilities/ohfax-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ohfax-com/agentic-access/ohfax-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ohfax-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ohfax-com/plans/ohfax-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ohfax-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ohfax-com/rules/ohfax-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ohfax-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ohfax-com/asyncapi/ohfax-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ohfax-com-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/ohfax-com/changelog/ohfax-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ohfax-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/ohfax-com/conventions/ohfax-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ohfax-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/ohfax-com/conventions/ohfax-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ohfax-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://ohfax.com/terms
- group: auth
  href: https://artifacts.apis.io/ohfax-com/authentication/ohfax-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ohfax-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ohfax-com/errors/ohfax-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ohfax-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ohfax-com/conformance/ohfax-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ohfax-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ohfax-com/llms/ohfax-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ohfax-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/ohfax-com/well-known/ohfax-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ohfax-com-security.txt
- group: auth
  href: https://artifacts.apis.io/ohfax-com/well-known/ohfax-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ohfax-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/ohfax-com/well-known/ohfax-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ohfax-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ohfax-com/hosts/ohfax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ohfax-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ohfax-com/vendors/ohfax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ohfax-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ohfax.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ohfax.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://ohfax.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://ohfax.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/ohfax-com/security/ohfax-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ohfax-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ohfax-com/security/ohfax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ohfax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ohfax.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ohfax.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://ohfax.com/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://app.ohfax.com/openapi.json
- group: agent
  title: ''
  type: llms.txt
  url: https://app.ohfax.com/llms.txt
created: '2026-11-19'
description: Oh Fax provides a simple web service to send PDFs as faxes to US and Canada numbers directly from a browser or API. Users can send a fax without an account, paying $2 per fax up to 100 pages. The platform offers a developer API with API keys, webhooks, and machine payments protocol for integration, plus pricing details for developers. It emphasizes ease of use, no subscription, and supports tracking fax status via a lookup page.
image: https://ohfax.com/og.png
layout: provider
modified: '2026-11-19'
name: Oh Fax
nav: Providers
network: true
overview: 'Oh Fax publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Balance API, Checkout API, and 5 more. Tagged areas include Fax, Payments, Cloud, and Communications.


  The Oh Fax catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Oh Fax''s developer surface includes changelog, authentication, getting-started guide, documentation, pricing, API reference, and 23 more developer resources.'
plans:
- name: Oh Fax Plans Pricing
  plan_count: 2
  slug: ohfax-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Oh Fax API Rules
  rule_count: 37
  severity_counts:
    error: 30
    hint: 0
    info: 6
    warn: 1
  slug: ohfax-com-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 19.5
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.75
  coverage:
    artifact_dirs: 19
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 52.6
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 31.0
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
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Oh Fax Authentication
  slug: ohfax-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Oh Fax Domain Security
  slug: ohfax-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Oh Fax Vulnerability Disclosure
  slug: ohfax-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ohfax-com
tags:
- Fax
- Payments
- Cloud
- Communications
website: https://ohfax.com/
---
