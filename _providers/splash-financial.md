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
  href: https://artifacts.apis.io/splash-financial/security/splash-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/splash-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.splashfinancial.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/splash-financial_stock/
- group: company
  title: ''
  type: Blog
  url: https://www.splashfinancial.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.splashfinancial.com/about-us/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.splashfinancial.com/disclaimers/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.splashfinancial.com/disclaimers/online-privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://my.splashfinancial.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/splashfinancial
- group: agent
  href: https://artifacts.apis.io/splash-financial/llms/splash-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/splash-financial-llms.txt
- group: agent
  href: https://artifacts.apis.io/splash-financial/well-known/splash-financial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/splash-financial-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/splash-financial/terms/splash-financial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/splash-financial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/splash-financial/privacy/splash-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/splash-financial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/splash-financial/eligibility/splash-financial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/splash-financial-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/splash-financial/ai-preferences/splash-financial-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/splash-financial-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/splash-financial/data-license/splash-financial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/splash-financial-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Splash Financial markets its origination technology to credit unions and community banks, but the only route to it is the "fill out the form and we'll contact you" partnerships page — there is no developer portal, and the live API host api.splashfinancial.com (an AWS API Gateway) answers every unauthenticated path, including /openapi.json, with {"message":"Not Found"} while robots.txt disallows /api/ and /partner/.
  evidence:
  - status: 200
    url: https://www.splashfinancial.com/about-us/partnerships
  - status: 404
    url: https://api.splashfinancial.com/openapi.json
  - status: 200
    url: https://www.splashfinancial.com/robots.txt
  - status: 200
    url: https://www.splashfinancial.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-08-05'
description: Splash Financial is a Cleveland, Ohio financial technology company and online lending marketplace, founded in 2013, that matches consumers with loan offers from a network of partner banks and credit unions rather than lending directly itself. The platform uses automated underwriting to prequalify borrowers and present competing offers across student loan refinancing, personal loans, debt consolidation, home equity lines of credit, in-school private student loans, and medical school loan refinancing. The company reports having helped more than 125,000 people refinance over $6 billion in loans. Splash also sells its origination technology to credit unions and community banks as a partner channel, but that integration is arranged through a business development contact form and no public developer portal, API reference, or machine-readable specification is published.
image: https://www.splashfinancial.com/favicon.ico
layout: provider
modified: '2026-08-05'
name: Splash Financial
nav: Providers
network: true
overview: 'Splash Financial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Lending, Student Loans, and Personal Loans.


  Splash Financial''s developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.79
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/splash-financial/splash-financial-2026-09-02T160500.png
security:
- kind: domain-security
  name: Splash Financial Domain Security
  slug: splash-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: splash-financial
tags:
- Company
- Financial Services
- Lending
- Student Loans
- Personal Loans
- Marketplace
- Fintech
- Debt Consolidation
- Home Equity
website: https://www.splashfinancial.com/
---
