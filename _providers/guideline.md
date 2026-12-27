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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://guideline.com
- group: operate
  title: ''
  type: Support
  url: https://help.guideline.com/en
- group: company
  title: ''
  type: Blog
  url: https://www.guideline.com/education
- group: start
  title: ''
  type: SignUp
  url: https://my.guideline.com/explore/get-started
- group: start
  title: ''
  type: Login
  url: https://my.guideline.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://my.guideline.com/agreements/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://my.guideline.com/agreements/tos
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Guideline
- group: auth
  title: ''
  type: Security
  url: https://www.guideline.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.guideline.com/security
- group: auth
  href: https://artifacts.apis.io/guideline/security/guideline-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/guideline-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/guideline/security/guideline-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/guideline-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/guideline/well-known/guideline-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/guideline-security.txt
- group: agent
  href: https://artifacts.apis.io/guideline/well-known/guideline-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guideline-well-known.yml
- group: auth
  href: https://artifacts.apis.io/guideline/security/guideline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guideline-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/guideline/llms/guideline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guideline-llms.txt
- group: commercial
  href: https://artifacts.apis.io/guideline/terms/guideline-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/guideline-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/guideline/eligibility/guideline-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/guideline-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/guideline/ai-preferences/guideline-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/guideline-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/guideline/data-license/guideline-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/guideline-data-license.yml
created: '2026-07-17'
description: Guideline (now offered as "Gusto 401(k) powered by Guideline") is a retirement benefits provider that delivers full-service, low-cost 401(k) and IRA plans to small and mid-sized businesses, tightly integrated with payroll so employee deductions and employer contributions sync automatically. Through its SEC-registered investment adviser subsidiary it offers managed, low-cost index-fund portfolios, recordkeeping, compliance and plan administration. Guideline reports serving 40,000+ businesses and 700,000+ savers with $10B+ in assets under management. It exposes no public developer API; this profile captures its identity, security posture, and machine-readable surfaces (security.txt, llms.txt) for the API Evangelist network.
image: https://cms-assets.guideline.com/Sponsor_dash_014e7269b8/public
layout: provider
modified: '2026-07-19'
name: Guideline
nav: Providers
network: true
overview: 'Guideline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retirement, 401k, IRA, and Financial Services.


  Guideline''s developer surface includes support, engineering blog, signup flow, and 17 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.48
      facet: regulatory
      mean: 18.8
      score: 28.7
      weight: 0.15
    base: 19.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 20.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guideline/guideline-2026-07-25T220423.png
security:
- kind: domain-security
  name: Guideline Domain Security
  slug: guideline-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Guideline Vulnerability Disclosure
  slug: guideline-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Guideline Trust Center
  slug: guideline-trust-center
  summary_line: SOC 2 Type II
slug: guideline
tags:
- Company
- Retirement
- 401k
- IRA
- Financial Services
- Fintech
- Payroll
- Investing
- Wealth Management
website: https://guideline.com
---
