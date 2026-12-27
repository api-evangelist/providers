---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
- group: agent
  href: https://artifacts.apis.io/next-insurance-com/llms/next-insurance-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/next-insurance-com-llms.txt
- group: other
  href: https://artifacts.apis.io/next-insurance-com/hosts/next-insurance-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/next-insurance-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/next-insurance-com/vendors/next-insurance-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/next-insurance-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.next-insurance.com/
- group: auth
  href: https://artifacts.apis.io/next-insurance-com/security/next-insurance-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/next-insurance-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.next-insurance.com/
- group: company
  title: ''
  type: Blog
  url: https://www.nextinsurance.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.nextinsurance.com/help-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nextinsurance.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nextinsurance.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/next-insurance-com/terms/next-insurance-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/next-insurance-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/next-insurance-com/privacy/next-insurance-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/next-insurance-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/next-insurance-com/eligibility/next-insurance-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/next-insurance-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/next-insurance-com/ai-preferences/next-insurance-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/next-insurance-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/next-insurance-com/data-license/next-insurance-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/next-insurance-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: MCP endpoint https://help.next-insurance.com/mcp returns 401 Unauthorized, indicating the API is behind authentication.
  evidence:
  - status: 401
    url: https://help.next-insurance.com/mcp
  reason: partner-login
  state: gated
created: '2026-10-28'
description: Next Insurance (ERGO NEXT Insurance) provides small business insurance solutions with fast quotes, instant coverage, and competitive rates tailored for over 1,300 professions. Founded in 2016 and part of ERGO Group AG under Munich Re, the company offers a digital platform for businesses to obtain insurance quickly and efficiently.
image: https://www.nextinsurance.com/wp-content/uploads/2026/01/OpenGraph_1200x630.jpg
layout: provider
modified: '2026-10-28'
name: Next Insurance
nav: Providers
network: true
overview: 'Next Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Small Business, Fintech, and US.


  Next Insurance''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.15
  coverage:
    artifact_dirs: 25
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.1
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/next-insurance-com/next-insurance-com-2026-11-03T140200.png
security:
- kind: authentication
  name: Next Insurance Authentication
  slug: next-insurance-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Next Insurance Domain Security
  slug: next-insurance-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: next-insurance-com
tags:
- Company
- Insurance
- Small Business
- Fintech
- US
website: https://www.next-insurance.com/
---
