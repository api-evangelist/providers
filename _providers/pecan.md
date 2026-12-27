---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pecan/plans/pecan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pecan-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.pecan.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://help.pecan.ai/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.pecan.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://www.pecan.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.pecan.ai/en/collections/3580335-getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pecan-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pecan.ai/pricing/
- group: start
  title: ''
  type: Login
  url: https://pecan.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pecan.ai/license-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pecan.ai/privacy/
- group: agent
  href: https://artifacts.apis.io/pecan/llms/pecan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pecan-llms.txt
- group: design
  href: https://artifacts.apis.io/pecan/conformance/pecan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pecan-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.pecan.ai/platform/data-security/
- group: auth
  href: https://artifacts.apis.io/pecan/security/pecan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pecan-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pecan/security/pecan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pecan-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://www.pecan.ai/contact/
- group: commercial
  href: https://artifacts.apis.io/pecan/terms/pecan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pecan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pecan/privacy/pecan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pecan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pecan/compliance/pecan-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pecan-compliance.yml
- group: other
  href: https://artifacts.apis.io/pecan/eligibility/pecan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pecan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pecan/ai-preferences/pecan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pecan-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pecan/data-license/pecan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pecan-data-license.yml
created: '2026-07-17'
description: Pecan AI is a predictive analytics platform that lets business teams generate machine-learning predictions without data-science expertise. Users describe a business question in natural language and Pecan builds, trains, and deploys predictive models for outcomes such as customer churn, lifetime value (LTV), lead scoring, demand forecasting, upsell and cross-sell, campaign ROAS, and fraud prevention. Predictions connect back to CRMs, marketing platforms, and BI dashboards through native integrations or an API. The company markets itself as a predictive AI agent built for business outcomes rather than raw models, and runs on AWS with ISO 27001 and SOC 2 Type II security certifications.
image: https://d11l08mk9rlgne.cloudfront.net/wp-content/uploads/2026/01/featured-image.png
layout: provider
modified: '2026-08-08'
name: Pecan
nav: Providers
network: true
overview: 'Pecan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Predictive Analytics, Machine Learning, and Data Science.


  Pecan''s developer surface includes documentation, engineering blog, getting-started guide, pricing, support, and 18 more developer resources.'
plans:
- name: Pecan Plans Pricing
  plan_count: 3
  slug: pecan-plans-pricing
random_paper: 39
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 30.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.47
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 31.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pecan/pecan-2026-09-02T150930.png
security:
- kind: domain-security
  name: Pecan Domain Security
  slug: pecan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pecan Trust Center
  slug: pecan-trust-center
  summary_line: ISO 27001, SOC 2 Type II
slug: pecan
tags:
- Company
- Artificial Intelligence
- Predictive Analytics
- Machine Learning
- Data Science
- Forecasting
- Business Intelligence
website: https://www.pecan.ai/
---
