---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'RESTful API giving customer engineering teams access to payroll runs, employee records, statutory submissions and reporting, with webhooks and OAuth 2.0. Documentation and sandbox access are provided '
  name: Workpay API
  slug: workpay-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/workpay/plans/workpay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workpay-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/workpay/sandbox/workpay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/workpay-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/workpay/security/workpay-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/workpay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/workpay/authentication/workpay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workpay-authentication.yml
- group: design
  href: https://artifacts.apis.io/workpay/conformance/workpay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workpay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/workpay/llms/workpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workpay-llms.txt
- group: auth
  href: https://artifacts.apis.io/workpay/well-known/workpay-learn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workpay-learn-security.txt
- group: agent
  href: https://artifacts.apis.io/workpay/well-known/workpay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workpay-well-known.yml
- group: other
  href: https://artifacts.apis.io/workpay/hosts/workpay-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/workpay-hosts.yml
- group: build
  href: https://artifacts.apis.io/workpay/integrations/workpay-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/workpay-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/workpay/vendors/workpay-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/workpay-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.myworkpay.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.myworkpay.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.myworkpay.com/blog/posts
- group: start
  title: ''
  type: Login
  url: https://app.myworkpay.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.myworkpay.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://learn.myworkpay.com/knowledge
- group: build
  title: ''
  type: Integrations
  url: https://www.myworkpay.com/integrations
- group: company
  title: ''
  type: Newsroom
  url: https://www.myworkpay.com/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myworkpay.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myworkpay.com/terms
- group: auth
  href: https://artifacts.apis.io/workpay/security/workpay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/workpay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/workpay/security/workpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workpay-domain-security.yml
created: '2026-12-24'
description: Workpay is a Nairobi-based, Y Combinator-backed HR and payroll platform for companies employing teams across Africa. It offers HRIS and self-service payroll, Employer of Record (EOR) hiring, outsourced payroll and statutory filing, expense, leave, attendance and performance management, plus embedded financial services such as earned wage access and payroll financing. Workpay advertises a REST API with webhooks and OAuth 2.0, but its API documentation and sandbox are only provided to customers during implementation.
image: https://cdn.prod.website-files.com/6127aba2d82aad1ff1b27831/615417d33bb89511ba46ce23_Favicon.png
layout: provider
modified: '2026-12-24'
name: Workpay
nav: Providers
network: true
overview: 'Workpay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payroll, Human Resources, Employer of Record, HRIS, and Africa.


  Workpay''s developer surface includes sandbox, authentication, pricing, engineering blog, support, and 18 more developer resources.'
plans:
- name: Workpay Plans Pricing
  plan_count: 4
  slug: workpay-plans-pricing
random_paper: 21
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 18.8
      score: 32.0
      weight: 0.15
    base: 28.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.7
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 76.8
    operational_transparency: 9.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Workpay Authentication
  slug: workpay-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Workpay Domain Security
  slug: workpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Workpay Vulnerability Disclosure
  slug: workpay-vulnerability-disclosure
  summary_line: no policy recorded
slug: workpay
tags:
- Payroll
- Human Resources
- Employer of Record
- HRIS
- Africa
- Fintech
- Company
website: https://www.myworkpay.com
---
