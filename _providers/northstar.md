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
- group: auth
  href: https://artifacts.apis.io/northstar/security/northstar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northstar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.northstarmoney.com/
- group: company
  title: ''
  type: Blog
  url: https://www.northstarmoney.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.northstarmoney.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.northstarmoney.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/northstar/terms/northstar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/northstar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/northstar/privacy/northstar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/northstar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/northstar/eligibility/northstar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/northstar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/northstar/ai-preferences/northstar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/northstar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/northstar/data-license/northstar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/northstar-data-license.yml
created: '2026-07-17'
description: Northstar is an employer-sponsored financial wellness benefit that helps employees understand, manage, and get the most out of their total compensation and personal finances. Delivered as a workplace benefit (offered by employers to their workforce), Northstar pairs financial guidance with tools for budgeting, saving, equity/compensation planning, and overall money management. The company is a fintech provider backed by GGV Capital. It was surfaced as a portfolio company and added to the API Evangelist network as a stub for enrichment. As of this enrichment pass, Northstar publishes a marketing site, blog, and legal pages, but exposes no public developer portal, API documentation, OpenAPI specification, SDKs, MCP server, or /.well-known discovery surface — its product is consumed as an employee benefit, not as a developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/northstar.png
layout: provider
modified: '2026-07-20'
name: Northstar
nav: Providers
network: true
overview: 'Northstar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Wellness, Employee Benefits, and Personal Finance.


  Northstar''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 18.8
      score: 11.9
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.63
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/northstar/northstar-2026-08-07T185527.png
security:
- kind: domain-security
  name: Northstar Domain Security
  slug: northstar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: northstar
tags:
- Company
- Fintech
- Financial Wellness
- Employee Benefits
- Personal Finance
- Compensation
- Human Resources
website: https://www.northstarmoney.com/
---
