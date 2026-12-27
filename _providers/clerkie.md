---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful API marketed to lenders for integrating loan portfolios with Clerkie's recovery platform — payment arrangement recommendations, multi-currency payment processing, delinquency intervention, and
  name: Clerkie API
  slug: clerkie-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.clerkie.io/
- group: start
  title: ''
  type: Portal
  url: https://www.getfiber.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.getfiber.ai/resources
- group: start
  title: ''
  type: SignUp
  url: https://app.clerkie.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://s3-us-west-2.amazonaws.com/clerkie-legal/Henry+Labs+-+Terms+of+Use.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://s3-us-west-2.amazonaws.com/clerkie-legal/Henry+Labs+-+Privacy+Policy.pdf
- group: agent
  href: https://artifacts.apis.io/clerkie/llms/clerkie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clerkie-llms.txt
- group: design
  href: https://artifacts.apis.io/clerkie/conformance/clerkie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clerkie-conformance.yml
- group: auth
  href: https://artifacts.apis.io/clerkie/security/clerkie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clerkie-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/clerkie/terms/clerkie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clerkie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clerkie/privacy/clerkie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clerkie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clerkie/eligibility/clerkie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clerkie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clerkie/ai-preferences/clerkie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clerkie-ai-preferences.yml
coverage:
  checked: '2026-08-09'
  detail: Clerkie markets a RESTful API to lenders on www.clerkie.io/lenders ("For developers, by developers") but ships no developer portal at all — docs.clerkie.io and developers.clerkie.io have no DNS, api.clerkie.io answers its root with a health payload and returns HTTP 500 on every documentation and discovery path, api.getfiber.ai returns 403 Forbidden on every path behind an AWS load balancer, and the only route to the API is a HubSpot "Contact Sales" form.
  evidence:
  - status: 200
    url: https://www.clerkie.io/lenders
  - status: 500
    url: https://api.clerkie.io/openapi.json
  - status: 403
    url: https://api.getfiber.ai/openapi.json
  - status: 404
    url: https://www.getfiber.ai/docs
  - status: 200
    url: https://share.hsforms.com/1EslFlOk3Q6Gc5rFLq26n1w5n2wx
  reason: sales-gate
  state: gated
created: '2026-08-09'
description: Clerkie, operated by Henry Labs Inc. and founded in San Francisco in 2016, is an AI-powered debt management and loan-recovery platform serving both consumers and institutional lenders. The consumer side offers a conversational financial assistant for budgeting, debt negotiation, and personalized repayment planning, while the B2B side — marketed as Fiber, launched in 2021 and now sold on its own domain getfiber.ai — gives lenders, banks, credit unions, and collection agencies an AI-driven recovery suite spanning CRM, an inventory management system (IMS), an AI agent, omnichannel communications, borrower scoring, a self-service payment portal, and workflow automation. Clerkie markets a RESTful API and multi-currency payment processing for lenders to integrate loan portfolios, real-time reporting, and automated repayment arrangements, but publishes no public developer documentation, machine-readable API contract, or self-serve developer portal — integration is arranged through
  a sales conversation. The company has raised over $41M from Left Lane Capital, Flourish Ventures, Vestigo Ventures, and Citibank.
image: https://www.clerkie.io/static/clerkie-logo-white-bc35b467de9da2a6e9ab4dfe5fc98170.png
layout: provider
modified: '2026-08-09'
name: Clerkie
nav: Providers
network: true
overview: 'Clerkie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Debt Management, Lending, and Loan Servicing.


  Clerkie''s developer surface includes developer portal, engineering blog, signup flow, and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 19.5
      score: 14.1
      weight: 0.15
    base: 14.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 14.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clerkie/clerkie-2026-09-02T145106.png
security:
- kind: domain-security
  name: Clerkie Domain Security
  slug: clerkie-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: clerkie
tags:
- Company
- Fintech
- Debt Management
- Lending
- Loan Servicing
- Debt Collection
- Payments
- Credit
- Financial Services
- Personal Finance
- AI Agents
- Consumer Finance
website: https://www.clerkie.io/
---
