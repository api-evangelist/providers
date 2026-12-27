---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: other
  title: IonQ
  type: ParentCompany
  url: https://apis.io/providers/ionq/
- group: auth
  href: https://artifacts.apis.io/oxford-science-enterprises/security/oxford-science-enterprises-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oxford-science-enterprises-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oxfordscienceenterprises.com
- group: company
  title: ''
  type: About
  url: https://oxfordscienceenterprises.com/what
- group: other
  title: ''
  type: Portfolio
  url: https://oxfordscienceenterprises.com/portfolio
- group: other
  title: ''
  type: Team
  url: https://oxfordscienceenterprises.com/who
- group: company
  title: ''
  type: Blog
  url: https://oxfordscienceenterprises.com/news
- group: operate
  title: ''
  type: Support
  url: https://oxfordscienceenterprises.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oxfordscienceenterprises.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oxfordscienceenterprises.com/terms-conditions
- group: commercial
  href: https://artifacts.apis.io/oxford-science-enterprises/terms/oxford-science-enterprises-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oxford-science-enterprises-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oxford-science-enterprises/privacy/oxford-science-enterprises-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oxford-science-enterprises-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oxford-science-enterprises/eligibility/oxford-science-enterprises-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oxford-science-enterprises-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/oxford-science-enterprises/data-license/oxford-science-enterprises-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oxford-science-enterprises-data-license.yml
created: '2026-07-17'
description: Oxford Science Enterprises (OSE) is an independent investment company and venture builder that transforms cutting-edge research from the University of Oxford into commercial companies tackling global challenges across deep tech, life sciences, and health tech. Operating on a "find, fund, build" model, OSE provides patient capital and hands-on company-building to Oxford science founders, backing 50+ flagship companies with a net asset value of around £1.3bn alongside 300+ co-investors. Notable outcomes include Oxford Ionics (acquired by IonQ) and Dark Blue Therapeutics. This is a company profile in the API Evangelist network; OSE is an investor and venture builder and does not publish a public API or developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oxford-science-enterprises.png
layout: provider
modified: '2026-07-20'
name: Oxford Science Enterprises
nav: Providers
network: true
overview: 'Oxford Science Enterprises is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Deep Tech, Health Tech, and Venture Capital.


  Oxford Science Enterprises'' developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oxford-science-enterprises/oxford-science-enterprises-2026-08-07T191210.png
security:
- kind: domain-security
  name: Oxford Science Enterprises Domain Security
  slug: oxford-science-enterprises-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oxford-science-enterprises
tags:
- Company
- Life Sciences
- Deep Tech
- Health Tech
- Venture Capital
- Investment
- University Spinouts
- Oxford
website: https://oxfordscienceenterprises.com
---
