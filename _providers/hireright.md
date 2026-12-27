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
  type: BlogRSS
  url: https://www.hireright.com/blog/feed
- group: company
  title: ''
  type: Website
  url: http://www.hireright.com/
- group: company
  title: ''
  type: About
  url: https://www.hireright.com/company
- group: company
  title: ''
  type: Partners
  url: https://www.hireright.com/partners
- group: operate
  title: ''
  type: Support
  url: https://help.hireright.com/en-US
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.hireright.com/en-US
- group: company
  title: ''
  type: Blog
  url: https://www.hireright.com/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hireright.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hireright.com/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://www.hireright.com/contact-us#form
- group: agent
  href: https://artifacts.apis.io/hireright/llms/hireright-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hireright-llms.txt
- group: agent
  href: https://artifacts.apis.io/hireright/well-known/hireright-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hireright-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hireright/security/hireright-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hireright-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hireright/security/hireright-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hireright-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.hireright.com/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/hireright/security/hireright-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hireright-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hireright.com/
- group: other
  href: https://artifacts.apis.io/hireright/compliance/hireright-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hireright-compliance.yml
created: '2026-07-17'
description: HireRight is a leading global provider of employment background screening, drug and health screening, and workforce verification services, helping more than 28,000 organizations across 200+ countries and territories run and manage their screening programs. Founded in 1990 and headquartered in Nashville, Tennessee, HireRight offers 250+ products and services spanning criminal, financial, identity, education and employment verification, compliance, driving records, and Form I-9 checks, and screened roughly 85 million people in 2025. HireRight does not publish a public developer REST API or developer portal; its integration surface is partner- and contract-based, delivered through 70+ prebuilt connectors with 45+ HCM and ATS partners (including Workday, ADP, Oracle, and UKG) and the Applicant Center candidate experience. This API Evangelist profile captures the company's public, machine-readable, and security/compliance surface (llms.txt, trust center, disclosure, domain security)
  rather than an open API.
image: https://www.hireright.com/assets/img/hr-default.jpg
layout: provider
modified: '2026-10-06'
name: HireRight
nav: Providers
network: true
overview: 'HireRight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Background Screening, Identity Verification, and Human Resources.


  HireRight''s developer surface includes support, engineering blog, signup flow, and 15 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 18.8
      score: 14.4
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hireright/hireright-2026-07-25T221304.png
security:
- kind: domain-security
  name: HireRight Domain Security
  slug: hireright-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HireRight Vulnerability Disclosure
  slug: hireright-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: HireRight Trust Center
  slug: hireright-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: hireright
tags:
- Company
- Enterprise
- Background Screening
- Identity Verification
- Human Resources
- Compliance
- Employment
- Recruiting
- Background Checks
website: http://www.hireright.com/
---
