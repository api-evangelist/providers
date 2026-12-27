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
- group: start
  title: ''
  type: Signup
  url: https://dave.com/register
- group: company
  title: ''
  type: Website
  url: https://dave.com
- group: company
  title: ''
  type: Blog
  url: https://dave.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.dave.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://dave.com/no-hidden-fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dave.com/terms-and-agreements
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dave.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dave-inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dave-inc
- group: auth
  href: https://artifacts.apis.io/dave/security/dave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dave-domain-security.yml
- group: other
  href: https://artifacts.apis.io/dave/privacy/dave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dave-privacy-policy.yml
created: '2026-07-17'
description: 'Dave is a U.S. consumer financial-technology company (Nasdaq: DAVE), founded in 2016 and headquartered in Los Angeles, that operates a mobile banking app serving roughly 14 million members. Its products include ExtraCash short-term cash advances of up to $500 (underwritten with its CashAI cash-flow model rather than credit scores), an FDIC-insured Dave Checking account with early direct deposit and Round-Up savings, and a Goals savings account. Banking services are provided through partner banks such as Coastal Community Bank. Dave is a consumer app and does not publish a first-party public developer API, SDKs, or a developer portal: there is no developer.dave.com / docs.dave.com, and api.dave.com is the app''s private, undocumented mobile backend. Programmatic access to Dave-held consumer data is aggregator-mediated — Dave both consumes Plaid (to let members link external accounts) and is reachable as a supported institution through open-finance aggregators. This profile captures
  its public identity, aggregator-only open-finance posture, commercial link surface, and domain-security posture.'
image: https://dave.com/icons/icon-512.png
layout: provider
modified: '2026-07-23'
name: Dave
nav: Providers
network: true
overview: 'Dave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Neobank, and Personal Finance.


  Dave''s developer surface includes signup flow, engineering blog, support, pricing, and 7 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.17
  coverage:
    artifact_dirs: 7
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dave/dave-2026-07-25T211429.png
security:
- kind: domain-security
  name: Dave Domain Security
  slug: dave-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dave
tags:
- Company
- Fintech
- Banking
- Neobank
- Personal Finance
- Cash Advance
- Financial Services
- Mobile Banking
- United States
- Open Finance
- Aggregator Access
- Plaid
website: https://dave.com
---
