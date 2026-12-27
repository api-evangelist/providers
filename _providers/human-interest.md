---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Partner GraphQL API for onboarding 401(k)/403(b) retirement plans, OpenID Connect single sign-on, and webhook event subscriptions.
  name: Human Interest GraphQL API
  slug: human-interest-graphql-api
artifact_total: 9
asyncapis:
- description: ''
  name: Human Interest Webhooks
  slug: human-interest-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/human-interest/plans/human-interest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/human-interest-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://humaninterest.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.humaninterest.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.humaninterest.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://humaninterest.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://humaninterest.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.humaninterest.com
- group: operate
  title: ''
  type: Support
  url: https://humaninterest.com/support
- group: company
  title: ''
  type: Blog
  url: https://humaninterest.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humaninterest.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humaninterest.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/human-interest/authentication/human-interest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/human-interest-authentication.yml
- group: design
  href: https://artifacts.apis.io/human-interest/conventions/human-interest-conventions.yml
  title: ''
  type: Conventions
  url: conventions/human-interest-conventions.yml
- group: design
  href: https://artifacts.apis.io/human-interest/conformance/human-interest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/human-interest-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.humaninterest.com/
- group: design
  href: https://artifacts.apis.io/human-interest/lifecycle/human-interest-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/human-interest-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/human-interest/asyncapi/human-interest-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/human-interest-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/human-interest/security/human-interest-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/human-interest-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/human-interest/security/human-interest-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/human-interest-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/human-interest/security/human-interest-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/human-interest-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/human-interest/security/human-interest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/human-interest-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/human-interest/llms/human-interest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/human-interest-llms.txt
- group: other
  href: https://artifacts.apis.io/human-interest/privacy/human-interest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/human-interest-privacy-policy.yml
created: '2026-07-17'
description: Human Interest is a fintech company providing affordable, full-service 401(k), 403(b), and IRA retirement plans built for small and medium-sized businesses. Founded to close the retirement savings gap, it combines automated plan administration, 600+ payroll integrations, and low-cost index-fund investing. For platforms and partners it publishes a GraphQL API (https://api.humaninterest.com/v1/graphql) that lets them onboard retirement plans end to end, integrate OpenID Connect single sign-on, and subscribe to webhook events, all documented at docs.humaninterest.com. Human Interest maintains a SafeBase trust center with SOC 1, SOC 2 Type 1 & 2, GLBA, and CCPA attestations plus a responsible-disclosure program.
finops:
- has_sources: true
  method: derived
  name: Human Interest Finops
  primary_unit: base + per eligible employee
  service_category: ''
  slug: human-interest-finops
  template: false
image: https://cdn.builder.io/api/v1/image/assets%2Fe2719c23b0574124be5a7ea31e5b5e3b%2Fc050d2c9eb53497bb95bab1b377daf4a
layout: provider
modified: '2026-07-19'
name: Human Interest
nav: Providers
network: true
overview: 'Human Interest is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Retirement, 401k, and Employee Benefits.


  The Human Interest catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Human Interest''s developer surface includes documentation, pricing, signup flow, support, engineering blog, authentication, and 17 more developer resources.'
plans:
- name: Human Interest Plans Pricing
  plan_count: 3
  slug: human-interest-plans-pricing
- name: Human Interest Price Estimates
  plan_count: 0
  slug: human-interest-price-estimates
random_paper: 20
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 18.8
      score: 35.6
      weight: 0.15
    base: 42.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.69
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 44.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: glba
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/human-interest/human-interest-2026-07-25T221647.png
security:
- kind: authentication
  name: Human Interest Authentication
  slug: human-interest-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Human Interest Domain Security
  slug: human-interest-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Human Interest Vulnerability Disclosure
  slug: human-interest-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Human Interest Trust Center
  slug: human-interest-trust-center
  summary_line: SOC 1, SOC 2 Type 1, SOC 2 Type 2
slug: human-interest
tags:
- Company
- Fintech
- Retirement
- 401k
- Employee Benefits
- Payroll
- GraphQL
website: https://humaninterest.com
---
