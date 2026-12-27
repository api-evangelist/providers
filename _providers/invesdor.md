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
- group: company
  title: ''
  type: Blog
  url: https://www.invesdor.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.invesdor.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/invesdor/security/invesdor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invesdor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.invesdor.com/
- group: operate
  title: ''
  type: Support
  url: https://faq.invesdor.com/
- group: company
  title: ''
  type: Blog
  url: https://www.invesdor.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.invesdor.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.invesdor.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.invesdor.com/data-privacy
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.invesdor.com/legal-notice
- group: commercial
  href: https://artifacts.apis.io/invesdor/terms/invesdor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/invesdor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/invesdor/privacy/invesdor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/invesdor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/invesdor/eligibility/invesdor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/invesdor-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/invesdor/data-license/invesdor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/invesdor-data-license.yml
created: '2026-07-17'
description: Invesdor is a pan-European crowdinvesting and digital investment platform that connects private and professional investors with companies raising capital through equity, subordinated loans, and bonds, with minimum tickets starting around EUR 250. Founded in Finland in 2012 and expanded through mergers with Finnest, Kapilendo, and Oneplanetcrowd, Invesdor now serves more than 180,000 investors across Europe and has channeled over EUR 600 million into more than 1,000 renewable-energy, scale-up, and SME financing rounds. It operates as a regulated investment firm under the EU Crowdfunding Service Provider (ECSP) regime. Invesdor does not currently publish a public developer API or developer portal; this profile tracks its public web, investor, and legal surface in the API Evangelist network.
image: https://live-credit.freetls.fastly.net/public/themes/invesdor-green/assets/share.png
layout: provider
modified: '2026-10-06'
name: Invesdor
nav: Providers
network: true
overview: 'Invesdor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crowdfunding, Investment, Fintech, and Crowdinvesting.


  Invesdor''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/invesdor/invesdor-2026-07-25T222741.png
security:
- kind: domain-security
  name: Invesdor Domain Security
  slug: invesdor-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: invesdor
tags:
- Company
- Crowdfunding
- Investment
- Fintech
- Crowdinvesting
- Capital Markets
- Renewable Energy
- Europe
website: https://www.invesdor.com/
---
