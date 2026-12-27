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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.concourse.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.concourse.co
- group: company
  title: ''
  type: Blog
  url: https://www.concourse.co/insights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.concourse.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.concourse.co/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.concourse.co/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.concourse.co/auth/sign-in
- group: auth
  href: https://artifacts.apis.io/concourse/security/concourse-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/concourse-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.concourse.co/security
- group: auth
  href: https://artifacts.apis.io/concourse/security/concourse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/concourse-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/concourse/llms/concourse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/concourse-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/concourseai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Concourse_ai
- group: commercial
  href: https://artifacts.apis.io/concourse/terms/concourse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/concourse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/concourse/privacy/concourse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/concourse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/concourse/compliance/concourse-compliance.yml
  title: ''
  type: Attestations
  url: compliance/concourse-compliance.yml
- group: other
  href: https://artifacts.apis.io/concourse/eligibility/concourse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/concourse-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/concourse/data-license/concourse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/concourse-data-license.yml
created: '2026-07-17'
description: Concourse builds AI agents for corporate finance teams. Its platform lets finance, accounting, and data teams query financial data in natural language, generate board and investor reporting with commentary, and run forecasts and scenarios against real-time data. Concourse connects natively to financial and operational systems including QuickBooks, NetSuite, Ramp, Snowflake, Salesforce, HubSpot, Stripe, Brex, Rippling, Gusto, BigQuery, and Databricks, and says it cuts manual finance work by over 75%. The company is SOC 2 Type II certified and backed by CRV, raising a $12M Series A alongside general availability. This profile was surfaced from a VC portfolio and enriched by the API Evangelist pipeline.
image: https://concourse.co/og.png
layout: provider
modified: '2026-07-18'
name: Concourse
nav: Providers
network: true
overview: 'Concourse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, AI Agents, Corporate Finance, and Financial Reporting.


  Concourse''s developer surface includes documentation, engineering blog, signup flow, and 15 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 17.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.92
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/concourse/concourse-2026-07-25T210223.png
security:
- kind: domain-security
  name: Concourse Domain Security
  slug: concourse-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Concourse Trust Center
  slug: concourse-trust-center
  summary_line: SOC 2
slug: concourse
tags:
- Company
- Fintech
- AI Agents
- Corporate Finance
- Financial Reporting
- FP&A
- Accounting
- Analytics
website: https://www.concourse.co/
---
