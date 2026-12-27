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
  href: https://artifacts.apis.io/numbi/security/numbi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numbi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/numbi/llms/numbi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/numbi-llms.txt
- group: company
  title: ''
  type: Website
  url: https://numbi.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://numbi.ai/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://numbi.ai/privacidad
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/numbiai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/numbi_ai
- group: company
  title: ''
  type: Blog
  url: https://numbi.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/backstartup
- group: commercial
  href: https://artifacts.apis.io/numbi/terms/numbi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/numbi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/numbi/privacy/numbi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/numbi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/numbi/eligibility/numbi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/numbi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/numbi/ai-preferences/numbi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/numbi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/numbi/data-license/numbi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/numbi-data-license.yml
created: '2026-07-17'
description: 'Numbi is a tech-enabled accounting and payroll firm for Colombian companies — especially SAS entities, SMBs, and startups. It pairs expert accountants with automation and AI to run monthly bookkeeping, taxes, payroll, and DIAN electronic-invoicing compliance. Numbi is a service rather than software or an ERP: it operates on top of a company''s existing accounting systems (Siigo and Alegra) instead of replacing them, ingesting documents (PDFs, XMLs, images) and keeping tax calendars and filings current. Founded in Bogotá and backed by Homebrew and Newtopia VC. No public developer API surface is published as of this pass.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/numbi.png
layout: provider
modified: '2026-07-20'
name: Numbi
nav: Providers
network: true
overview: 'Numbi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Accounting, Payroll, and Tax Compliance.


  Numbi''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 18.8
      score: 9.6
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.62
  coverage:
    artifact_dirs: 11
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/numbi/numbi-2026-08-07T185727.png
security:
- kind: domain-security
  name: Numbi Domain Security
  slug: numbi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: numbi
tags:
- Company
- Fintech
- Accounting
- Payroll
- Tax Compliance
- Bookkeeping
- Colombia
website: https://numbi.ai
---
