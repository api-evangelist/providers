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
  type: Website
  url: https://lexyomlaw.com
- group: company
  title: ''
  type: Blog
  url: https://lexyomlaw.com/blog
- group: company
  title: ''
  type: News
  url: https://lexyomlaw.com/news
- group: company
  title: ''
  type: About
  url: https://lexyomlaw.com/about
- group: operate
  title: ''
  type: Contact
  url: https://lexyomlaw.com/contact
- group: operate
  title: ''
  type: Support
  url: https://lexyomlaw.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://lexyomlaw.com/become-a-client
- group: start
  title: ''
  type: Login
  url: https://lexyomlaw.com/signin
- group: start
  title: ''
  type: ClientPortal
  url: https://lexyomlaw.com/portal
- group: auth
  href: https://artifacts.apis.io/lexyom/security/lexyom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexyom-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lexyom/llms/lexyom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lexyom-llms.txt
created: '2026-07-17'
description: 'Lexyom (Lexyom LLP) is a law firm operating at lexyom.com, which redirects to lexyomlaw.com. The firm markets legal services to financial-services companies: financial institution setup, company registration, broker licensing, proprietary-trading ("prop firm") licensing, trademark registration and IP protection, retainer representation, and contract drafting and review. Published offices are New York (450 Park Avenue) and Dubai (DIFC Gate Village), with stated emphasis on US and MENA cross-border regulation. The public web property is a client-rendered single-page application with a marketing site, a blog, a news section, a "Become a Client" intake flow, and an authenticated client portal (matters, contracts, documents, invoices, trademarks). Lexyom publishes no public API, developer portal, API documentation, SDKs, or machine-readable specifications as of this enrichment pass.'
image: https://lexyomlaw.com/assets/lexyom-logo-copper-Dk_OSynZ.png
layout: provider
modified: '2026-07-19'
name: Lexyom
nav: Providers
network: true
overview: 'Lexyom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Services, Law Firms, and Financial Services.


  Lexyom''s developer surface includes engineering blog, product news, support, signup flow, and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lexyom/lexyom-2026-07-25T225007.png
security:
- kind: domain-security
  name: Lexyom Domain Security
  slug: lexyom-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lexyom
tags:
- Company
- Legal
- Legal Services
- Law Firms
- Financial Services
- Regulatory Compliance
- Licensing
- Trademarks
- Intellectual Property
- Corporate Services
- MENA
website: https://lexyomlaw.com
---
