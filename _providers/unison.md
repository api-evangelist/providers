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
  type: BlogRSS
  url: https://www.unison.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/unison/security/unison-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unison-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unison.com/
- group: company
  title: ''
  type: Blog
  url: https://www.unison.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.unison.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.unison.com/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unison.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unison.com/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/firstrex
- group: agent
  href: https://artifacts.apis.io/unison/llms/unison-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unison-llms.txt
- group: commercial
  href: https://artifacts.apis.io/unison/terms/unison-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unison-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unison/privacy/unison-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unison-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unison/eligibility/unison-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unison-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/unison/data-license/unison-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unison-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: 'Unison is a consumer home-equity investment manager whose only software products are the www.unison.com Webflow marketing site and the MyUnison agreement portal: its 308-URL sitemap contains no developer, API or docs page, /developers, /developer, /api and /docs all 404, api.unison.com, developer.unison.com and docs.unison.com do not resolve, the /partnership page is a business-development contact form with no technical integration surface, and the company GitHub org (github.com/firstrex, Unison''s pre-rebrand name) holds only hiring mini-projects and forked style guides — so there is no developer program to profile, only a provider-published llms.txt.'
  evidence:
  - status: 200
    url: https://www.unison.com/llms.txt
  - status: 200
    url: https://www.unison.com/sitemap.xml
  - status: 404
    url: https://www.unison.com/developers
  - status: 404
    url: https://www.unison.com/api
  - status: 404
    url: https://www.unison.com/openapi.json
  - status: 404
    url: https://www.unison.com/.well-known/agent-card.json
  - status: 404
    url: https://www.unison.com/.well-known/agent.json
  - status: 404
    url: https://www.unison.com/.well-known/security.txt
  - status: 200
    url: https://www.unison.com/partnership
  - status: 200
    url: https://github.com/firstrex
  reason: no-developer-program
  state: none
created: '2026-09-02'
description: Unison (Unison Home Ownership Investors, headquartered in San Francisco with a second office in Omaha, and formerly FirstREX) is a residential home-equity investment manager that pioneered the equity sharing agreement and institutionalized the Home Equity Investment (HEI) asset class. Its consumer products are the Equity Sharing Agreement — up to roughly $500,000 in cash with no monthly payments and no interest, in exchange for a share of the home's future change in value over a 30-year term — and the Equity Sharing Home Loan, a fixed below-market-rate, interest-only mortgage. Unison securitizes its agreements and sells them to institutional investors, including a $300 million equity sharing home loan purchase partnership with Carlyle. It reaches homeowners through www.unison.com and services existing agreements through the MyUnison portal at my.unison.com. Unison publishes no public developer program, no API reference, no SDKs and no machine-readable contract of any kind; the
  only agent-facing artifact it serves is an llms.txt at the site root.
image: https://cdn.prod.website-files.com/688b907742517387194e886d/688bcf59a60dac663e6ab4c4_Unison%20symbol%20square%20brand.png
layout: provider
modified: '2026-10-06'
name: Unison
nav: Providers
network: true
overview: 'Unison is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Real Estate, and Home Equity.


  Unison''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.7
  coverage:
    artifact_dirs: 11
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unison/unison-2026-10-11T193953.png
security:
- kind: domain-security
  name: Unison Domain Security
  slug: unison-domain-security
  summary_line: TLSv1.3 · DMARC
slug: unison
tags:
- Company
- Financial Services
- Fintech
- Real Estate
- Home Equity
- Mortgage
- Consumer Finance
- Investment Management
website: https://www.unison.com/
---
