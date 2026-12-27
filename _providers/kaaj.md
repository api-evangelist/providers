---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kaaj's REST API for submitting borrower application packages and receiving decision-ready credit analysis, with webhook callbacks. Access is authenticated (the base host requires credentials) and prov
  name: Kaaj Underwriting API
  slug: kaaj-underwriting-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/kaaj/plans/kaaj-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaaj-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://kaaj.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kaaj.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kaaj.ai/
- group: company
  title: ''
  type: Blog
  url: https://kaaj.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://kaaj.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://kaaj.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kaaj.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kaaj.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://kaaj.trust.site
- group: auth
  title: ''
  type: Compliance
  url: https://kaaj.trust.site
- group: agent
  href: https://artifacts.apis.io/kaaj/llms/kaaj-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaaj-llms.txt
- group: auth
  href: https://artifacts.apis.io/kaaj/security/kaaj-trust-center.yml
  title: Trust Center Profile
  type: TrustCenter
  url: security/kaaj-trust-center.yml
- group: design
  href: https://artifacts.apis.io/kaaj/conformance/kaaj-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kaaj-conformance.yml
- group: auth
  href: https://artifacts.apis.io/kaaj/security/kaaj-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaaj-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kaaj/well-known/kaaj-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaaj-well-known.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kaaj-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/kaaj_ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Kaaj-ai
- group: other
  href: https://artifacts.apis.io/kaaj/privacy/kaaj-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kaaj-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kaaj/compliance/kaaj-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kaaj-compliance.yml
created: '2026-07-17'
description: Kaaj is the agentic AI underwriting operating system for small business (SMB) lending. It helps lenders, brokers, equipment finance companies, merchant cash advance (MCA) funders, and community banks turn messy borrower packages into decision-ready credit analysis in under five minutes. Specialized AI agents handle document intake and classification across 40+ document types, Know-Your- Business (KYB) verification, bank statement analysis and cash-flow spreading, fraud and document-tampering detection, and evidence-backed credit memo generation, with a human-in-the-loop by design. Kaaj layers onto existing underwriting operations through email intake, embedded forms, a REST API with webhooks, and CRM/LOS integrations (Salesforce, HubSpot, Dynamics). Founded in San Francisco in 2024 by Utsav Shah and Shivi Sharma, Kaaj is SOC 2 Type II compliant and has processed over $15B in loan originations.
image: https://kaaj.ai/og/homepage.png
layout: provider
modified: '2026-07-19'
name: Kaaj
nav: Providers
network: true
overview: 'Kaaj is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Underwriting, and Credit Risk.


  Kaaj''s developer surface includes documentation, engineering blog, pricing, support, YouTube channel, and 16 more developer resources.'
plans:
- name: Kaaj Plans Pricing
  plan_count: 4
  slug: kaaj-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.5
      facet: regulatory
      mean: 16.6
      score: 13.3
      weight: 0.15
    base: 29.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 28.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kaaj/kaaj-2026-07-25T223400.png
security:
- kind: domain-security
  name: Kaaj Domain Security
  slug: kaaj-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Kaaj Trust Center
  slug: kaaj-trust-center
  summary_line: SOC 2 Type II
slug: kaaj
tags:
- Company
- Fintech
- Lending
- Underwriting
- Credit Risk
- Small Business
- Artificial Intelligence
- AI Agents
- Document Intelligence
- KYB
- Fraud Prevention
- Bank Statement Analysis
website: https://kaaj.ai/
---
