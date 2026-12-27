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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.datameer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.datameer.com/datameer/
- group: start
  title: ''
  type: GettingStarted
  url: https://quickstarts.snowflake.com/guide/getting_started_datameer/
- group: start
  title: ''
  type: SignUp
  url: https://www.datameer.com/get-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datameer.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://help.datameer.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.datameer.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datameer.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datameer.com/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.datameer.cloud/
- group: auth
  href: https://artifacts.apis.io/datameer/security/datameer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datameer-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/datameer/terms/datameer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datameer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datameer/privacy/datameer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datameer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datameer/eligibility/datameer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datameer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/datameer/ai-preferences/datameer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/datameer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/datameer/data-license/datameer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datameer-data-license.yml
created: '2026-07-17'
description: Datameer is a business analytics and data transformation platform purpose-built to run natively inside Snowflake. It lets data engineers, warehouse administrators, and business users collaboratively prep, govern, and deliver analytics-ready data through visual no-code/low-code workflows, SQL, version control, data-quality checks, pipeline automation, cost monitoring, and AI-assisted documentation. Datameer operates as a SaaS application layered over Snowflake rather than exposing a public developer REST API; this profile, originally surfaced as a Kleiner Perkins portfolio lead, has been enriched from the company's public web surface (documentation, trust center, legal, and blog).
image: https://www.datameer.com/wp-content/uploads/2021/08/Datameer-Logo-Navy-Blue-with-Green-Dot.svg
layout: provider
modified: '2026-07-18'
name: Datameer
nav: Providers
network: true
overview: 'Datameer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Analytics, Data, and Data Transformation.


  Datameer''s developer surface includes documentation, getting-started guide, signup flow, pricing, support, engineering blog, and 10 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 21.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 21.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datameer/datameer-2026-07-25T211338.png
security:
- kind: domain-security
  name: Datameer Domain Security
  slug: datameer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datameer
tags:
- Company
- Enterprise
- Analytics
- Data
- Data Transformation
- Snowflake
- Business Intelligence
- Data Engineering
- Data Quality
website: https://www.datameer.com/
---
