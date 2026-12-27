---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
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
api_count: 2
apis:
- description: 'Real-time fraud and risk detection API surface. Customers stream user events and transactions to a DataVisor integration endpoint and receive detection results, risk scores and reason codes back. The '
  name: DataVisor Fraud and Risk Platform API
  slug: fraud-and-risk-platform
- description: Device intelligence surface. The dEdge SDK is embedded in an iOS app, Android app or HTML5 web page, sends encrypted device data to the dEdge server, and receives a device token. That token is then us
  name: DataVisor dEdge Device Intelligence WebAPI
  slug: dedge-device-intelligence
artifact_total: 5
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datavisor.com/intelligence-center/ebooks/fraud-prevention-pricing-infographic
- group: commercial
  href: https://artifacts.apis.io/datavisor/plans/datavisor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datavisor-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.datavisor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.datavisor.com/integrations/datavisor-integration-guide-for-comprehensive-fraud-solution
- group: docs
  title: ''
  type: APIReference
  url: https://www.datavisor.com/datavisor-api-guide
- group: operate
  title: ''
  type: Support
  url: https://datavisor.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.datavisor.com/blog
- group: company
  title: ''
  type: About
  url: https://www.datavisor.com/about
- group: company
  title: ''
  type: Careers
  url: https://apply.workable.com/datavisor-jobs/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/datavisor/
- group: company
  title: ''
  type: Partners
  url: https://www.datavisor.com/partners
- group: other
  title: ''
  type: Marketplace
  url: https://azuremarketplace.microsoft.com/en/marketplace/apps/datavisor.datavisor_dcube
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datavisor.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datavisor.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/datavisor/conformance/datavisor-conformance.yml
  title: ''
  type: Compliance
  url: conformance/datavisor-conformance.yml
- group: auth
  href: https://artifacts.apis.io/datavisor/authentication/datavisor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datavisor-authentication.yml
- group: design
  href: https://artifacts.apis.io/datavisor/conventions/datavisor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datavisor-conventions.yml
- group: design
  href: https://artifacts.apis.io/datavisor/conformance/datavisor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datavisor-conformance.yml
- group: auth
  href: https://artifacts.apis.io/datavisor/security/datavisor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datavisor-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/datavisor/llms/datavisor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datavisor-llms.txt
- group: commercial
  href: https://artifacts.apis.io/datavisor/terms/datavisor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datavisor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datavisor/privacy/datavisor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datavisor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datavisor/eligibility/datavisor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datavisor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/datavisor/ai-preferences/datavisor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/datavisor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/datavisor/data-license/datavisor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datavisor-data-license.yml
created: '2026-08-01'
description: 'DataVisor is a Mountain View, California fraud and risk platform company founded in 2013 that applies unsupervised machine learning, rules, device intelligence and link analysis to detect fraud and financial crime in real time for banks, credit unions, fintechs, digital payments, life insurance and digital enterprises. The platform covers ACH and wire fraud, account onboarding, application fraud, account takeover, card fraud, check fraud, FinCrime/AML and promotion abuse, and is delivered as an API-integrated detection engine: customers stream events to a DataVisor integration endpoint over real-time synchronous HTTPS REST (TLS 1.2) or batch/cloud-bucket pipes, and consume detection results, scores and reason codes back through APIs or bucket push. Named product modules include the Fraud and Risk Platform, the dEdge device intelligence SDK and WebAPI, dOps fraud and risk operations, dVecto managed ML detection, the UML Modeling Studio and the Vera conversational AI agent. API
  references and the integration guide are published publicly, but the API guide itself, the detailed endpoint documentation and the admin console are gated behind customer accounts and technical account managers.'
image: https://cdn.prod.website-files.com/6761698ddf0927f45e0c6407/69a89878e0d86861b9163582_DataVisor-OG.png
layout: provider
modified: '2026-08-01'
name: DataVisor
nav: Providers
network: true
overview: 'DataVisor is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fraud Prevention, AML, Financial Crime, and Risk Management.


  DataVisor''s developer surface includes pricing, documentation, API reference, support, engineering blog, authentication, and 19 more developer resources.'
plans:
- name: DataVisor Plans Pricing
  plan_count: 0
  slug: datavisor-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 20.4
      score: 20.4
      weight: 0.15
    base: 24.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.95
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 25.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datavisor/datavisor-2026-08-07T164143.png
security:
- kind: authentication
  name: DataVisor Authentication
  slug: datavisor-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: DataVisor Domain Security
  slug: datavisor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datavisor
tags:
- Company
- Fraud Prevention
- AML
- Financial Crime
- Risk Management
- Machine Learning
- Artificial Intelligence
- Device Intelligence
- Banking
- Payments
- Compliance
website: https://www.datavisor.com/
---
