---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/equity-residential/security/equity-residential-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equity-residential-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/equity-residential
- group: company
  title: Equity Residential
  type: Website
  url: https://www.equityapartments.com
- group: company
  title: Investors - Equity Residential
  type: Investor Relations
  url: https://investors.equityapartments.com
- group: build
  title: Equity Residential on GitHub
  type: GitHubOrganization
  url: https://github.com/equityresidential
- group: company
  title: Equity Apartments Blog
  type: Blog
  url: https://blog.equityapartments.com/
- group: start
  title: MyEquity Resident Sign In
  type: Login
  url: https://login.equityapartments.com/
- group: commercial
  title: State Privacy Notice
  type: PrivacyPolicy
  url: https://privacy.equityapartments.com/
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://www.equityapartments.com/terms
- group: agent
  href: https://artifacts.apis.io/equity-residential/llms/equity-residential-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/equity-residential-llms.txt
- group: commercial
  href: https://artifacts.apis.io/equity-residential/plans/equity-residential-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/equity-residential-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/equity-residential/rate-limits/equity-residential-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/equity-residential-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/equity-residential/terms/equity-residential-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/equity-residential-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/equity-residential/privacy/equity-residential-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/equity-residential-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/equity-residential/eligibility/equity-residential-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/equity-residential-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/equity-residential/ai-preferences/equity-residential-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/equity-residential-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/equity-residential/data-license/equity-residential-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/equity-residential-data-license.yml
coverage:
  checked: '2026-09-06'
  detail: 'Equity Residential is an apartment REIT with no developer program of any kind: six hosts were probed for the full /.well-known/ discovery set plus /apis.json, /apis.yml and /openapi.json and not one document was served, the first-party GitHub organization has zero public repositories, and the only api.* host in the namespace (api.eqr.com) is an undocumented F5 BIG-IP gateway that rejects every unauthenticated request.'
  evidence:
  - status: 403
    url: https://api.eqr.com/openapi.json
  - status: 404
    url: https://login.equityapartments.com/.well-known/openid-configuration
  - status: 302
    url: https://www.equityapartments.com/.well-known/api-catalog
  - status: 200
    url: https://api.github.com/orgs/equityresidential/repos
  - status: 200
    url: https://www.equityapartments.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-03-24'
description: 'Equity Residential (NYSE: EQR) is an S&P 500 company and one of the largest publicly traded apartment real estate investment trusts (REITs) in the United States. The company owns and operates high-quality apartment communities in affluent, dynamic urban and high-density suburban markets where today''s renters want to live, work, and play.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/equity-residential.png
layout: provider
modified: '2026-09-06'
name: Equity Residential
nav: Providers
network: true
overview: 'Equity Residential is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Apartments, Fortune 500, Housing, Multifamily, and Property Management.


  Equity Residential''s developer surface includes engineering blog and 16 more developer resources.'
plans:
- name: Equity Residential Plans Pricing
  plan_count: 0
  slug: equity-residential-plans-pricing
press:
- date: ''
  title: Equity Residential saw AI, automation bump in 2025
  url: https://www.multifamilydive.com/news/equity-residential-2025-earnings-q4/811880/
- date: ''
  title: Big apartment landlords lean in to AI and proptechs as ...
  url: https://funnelleasing.com/businessinsider_ai_proptech_adds_business_flexibility/
- date: ''
  title: 'AI in Residential Real Estate: Efficiency Gains and Equity ...'
  url: https://papers.ssrn.com/sol3/Delivery.cfm/6784680.pdf?abstractid=6784680&mirid=1
- date: ''
  title: Dirk Wakeham's Post
  url: https://www.linkedin.com/posts/dirkwakeham_avalonbay-communities-and-equity-residential-activity-7463285335716704256-Sf7l
- date: ''
  title: eqr-def14a_20200625.htm
  url: https://www.sec.gov/Archives/edgar/data/906107/000156459020017733/eqr-def14a_20200625.htm
random_paper: 10
rate_limits:
- limit_count: 0
  name: Equity Residential Rate Limits
  slug: equity-residential-rate-limits
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.43
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/equity-residential/equity-residential-2026-06-20T180807.png
security:
- kind: domain-security
  name: Equity Residential Domain Security
  slug: equity-residential-domain-security
  summary_line: TLSv1.3 · DMARC
slug: equity-residential
tags:
- Apartments
- Fortune 500
- Housing
- Multifamily
- Property Management
- Real Estate
- REIT
website: https://www.equityapartments.com
---
