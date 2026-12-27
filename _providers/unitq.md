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
api_count: 2
apis:
- description: Ingest feedback data into unitQ to centralize feedback from systems without a native integration. Publicly named on the unitQ integrations page; the API reference is in the login-gated help center (he
  name: unitQ User Feedback Upload API
  slug: unitq-user-feedback-upload-api
- description: Enrich feedback from any source with metadata such as user attributes, platform details, and KPIs like CSAT and NPS. Publicly named on the unitQ integrations page; the API reference is in the login-ga
  name: unitQ Data Enrichment API
  slug: unitq-data-enrichment-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.unitq.com/
- group: company
  title: ''
  type: Blog
  url: https://www.unitq.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.unitq.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://monitor.unitq.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unitq.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unitq.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unitq.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.unitq.com/security/
- group: auth
  href: https://artifacts.apis.io/unitq/security/unitq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unitq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/unitq/security/unitq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unitq-domain-security.yml
- group: design
  href: https://artifacts.apis.io/unitq/lifecycle/unitq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unitq-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/unitq/llms/unitq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unitq-llms.txt
- group: commercial
  href: https://artifacts.apis.io/unitq/terms/unitq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unitq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unitq/privacy/unitq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unitq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unitq/compliance/unitq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/unitq-compliance.yml
- group: other
  href: https://artifacts.apis.io/unitq/eligibility/unitq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unitq-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/unitq/data-license/unitq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unitq-data-license.yml
created: '2026-07-17'
description: unitQ is an AI-powered customer feedback and product quality platform founded in 2018 and backed by Accel and Creandum. It unifies feedback from support tickets, app-store reviews, social channels, and surveys into a real-time quality signal (the unitQ Score) across products including monitorQ, supportQ, metricQ, socialQ, competeQ, interviewQ, and agentQ. unitQ publicly names a User Feedback Upload API for ingesting feedback data and a Data Enrichment API for attaching user attributes, platform details, and KPIs such as CSAT and NPS to feedback; the API reference lives in its login-gated help center.
image: https://www.unitq.com/favicon/android-icon-192x192.png
layout: provider
modified: '2026-07-21'
name: unitQ
nav: Providers
network: true
overview: 'unitQ is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Customer Feedback, Product Quality, and Feedback Analytics.


  unitQ''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 21.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.85
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 20.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unitq/unitq-2026-09-02T164927.png
security:
- kind: domain-security
  name: unitQ Domain Security
  slug: unitq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: unitQ Trust Center
  slug: unitq-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, GDPR
slug: unitq
tags:
- Company
- Artificial Intelligence
- Customer Feedback
- Product Quality
- Feedback Analytics
- Support Experience
- Voice of Customer
website: https://www.unitq.com/
---
