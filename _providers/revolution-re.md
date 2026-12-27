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
  band: agent-aware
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://revolutionre.com/
- group: docs
  title: ''
  type: Documentation
  url: https://revolutionre.com/documentation
- group: company
  title: ''
  type: Blog
  url: https://revolutionre.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://revolutionre.com/pricing
- group: start
  title: ''
  type: Login
  url: https://bi.revolutionre.com/
- group: operate
  title: ''
  type: Support
  url: https://bi.revolutionre.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revolutionre.com/master-saas-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/61900679
- group: auth
  title: ''
  type: TrustCenter
  url: https://revolutionre.com/data-security
- group: auth
  title: ''
  type: Compliance
  url: https://revolutionre.com/data-security
- group: auth
  href: https://artifacts.apis.io/revolution-re/security/revolution-re-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revolution-re-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/revolution-re/terms/revolution-re-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/revolution-re-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/revolution-re/privacy/revolution-re-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/revolution-re-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/revolution-re/compliance/revolution-re-compliance.yml
  title: ''
  type: Attestations
  url: compliance/revolution-re-compliance.yml
- group: other
  href: https://artifacts.apis.io/revolution-re/eligibility/revolution-re-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/revolution-re-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/revolution-re/ai-preferences/revolution-re-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/revolution-re-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/revolution-re/data-license/revolution-re-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/revolution-re-data-license.yml
created: '2026-07-17'
description: Revolution RE (RevRE) is a data intelligence platform for the multifamily real estate industry. It transforms disconnected property, operational, and financial data from property management systems into standardized, actionable insight via interactive BI dashboards, AI-driven benchmarking, and ETL standardization. Its suite includes a BI Tool for portfolio performance, Data Plus for AI insights and market benchmarks, an ETL & standardization layer that cleans and normalizes PMS data, and data licensing covering submarket rent, occupancy, and expense benchmarks across 25+ U.S. markets. RevRE serves 500k+ units across the U.S. and Canada, is trusted by 20 of the NMHC top 50 property managers, holds a 4.9/5 rating on G2, and is SOC 2 audited. A developer/API layer for partners building on the standardized multifamily data layer is announced as "launching soon".
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/revolution-re.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.revolutionre.com over HTTP.
  name: Revolution RE MCP Server
  slug: revolution-re
modified: '2026-07-20'
name: Revolution RE
nav: Providers
network: true
overview: 'Revolution RE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Multifamily, and Data Intelligence.


  Revolution RE''s developer surface includes documentation, engineering blog, pricing, support, and 13 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 21.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.82
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 21.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/revolution-re/revolution-re-2026-09-02T153728.png
security:
- kind: domain-security
  name: Revolution RE Domain Security
  slug: revolution-re-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Revolution RE Trust Center
  slug: revolution-re-trust-center
  summary_line: SOC 2
slug: revolution-re
tags:
- Company
- Real Estate
- PropTech
- Multifamily
- Data Intelligence
- Business Intelligence
- Benchmarking
- ETL
- Analytics
website: https://revolutionre.com/
---
