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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/preql/security/preql-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/preql-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.preql.ai/security
- group: auth
  href: https://artifacts.apis.io/preql/security/preql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preql-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.preql.ai/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.preql.com/
- group: company
  title: ''
  type: Blog
  url: https://www.preql.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.preql.com/sign-in
- group: start
  title: ''
  type: Login
  url: https://app.preql.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.preql.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.preql.ai/privacy-notice
- group: commercial
  href: https://artifacts.apis.io/preql/terms/preql-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/preql-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/preql/privacy/preql-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/preql-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/preql/eligibility/preql-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/preql-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/preql/ai-preferences/preql-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/preql-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/preql/data-license/preql-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/preql-data-license.yml
created: '2026-07-17'
description: Preql (preql.ai) is an enterprise data platform that automates data cleaning, reconciliation, and semantic modeling to deliver the trustworthy context layer that AI agents and business analytics depend on. Its agentic platform combines Agentic Semantic Modeling, Data Cleaning Agents, and AI-Powered Reporting to automatically resolve data mismatches, schema drift, and anomalies across ERP, CRM, HR, and expense systems without manual intervention, serving finance, operations, revenue, and executive decision-making at large enterprises. The company was surfaced as a portfolio company of Bessemer Venture Partners and Felicis, and added to the API Evangelist network. Preql does not currently publish a public developer API, developer portal, or API reference; this profile captures its public company identity, help center, and web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/preql.png
layout: provider
modified: '2026-07-20'
name: Preql
nav: Providers
network: true
overview: 'Preql is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developers, Data, Artificial Intelligence, and Analytics.


  Preql''s developer surface includes engineering blog, signup flow, and 13 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 13.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/preql/preql-2026-09-02T151939.png
security:
- kind: domain-security
  name: Preql Domain Security
  slug: preql-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Preql Vulnerability Disclosure
  slug: preql-vulnerability-disclosure
  summary_line: no policy recorded
slug: preql
tags:
- Company
- Developers
- Data
- Artificial Intelligence
- Analytics
- Data Cleaning
- Semantic Modeling
- Enterprise
website: https://www.preql.ai/
---
