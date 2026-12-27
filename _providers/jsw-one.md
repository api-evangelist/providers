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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/jsw-one/plans/jsw-one-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jsw-one-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jsw-one/rate-limits/jsw-one-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jsw-one-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/jsw-one/security/jsw-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jsw-one-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jswonemsme.com/
- group: company
  title: ''
  type: About
  url: https://www.jswonemsme.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.jswonemsme.com/help-support
- group: company
  title: ''
  type: Blog
  url: https://www.jswonemsme.com/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JSWOne
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jswonemsme.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jswonemsme.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.jswonemsme.com/login
- group: agent
  href: https://artifacts.apis.io/jsw-one/llms/jsw-one-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jsw-one-llms.txt
- group: agent
  href: https://artifacts.apis.io/jsw-one/llms/jsw-one-homes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jsw-one-homes-llms.txt
- group: commercial
  href: https://artifacts.apis.io/jsw-one/terms/jsw-one-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jsw-one-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jsw-one/privacy/jsw-one-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jsw-one-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jsw-one/eligibility/jsw-one-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jsw-one-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jsw-one/ai-preferences/jsw-one-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jsw-one-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jsw-one/data-license/jsw-one-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jsw-one-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: JSW One is a B2B materials marketplace with no developer program of any kind - the api., developer., docs. and apis. subdomains of jswonemsme.com do not resolve in DNS, /openapi.json, /swagger.json, /graphql, /api-docs and every /.well-known/ path return a hard 404 on www.jswonemsme.com and www.jswonehomes.com, the 830-URL sitemap contains no developer or reference section, and the company's own GitHub org (github.com/JSWOne, 10 public repos) ships CI actions and internal automation but no SDK, spec or client library.
  evidence:
  - status: 404
    url: https://www.jswonemsme.com/openapi.json
  - status: 404
    url: https://www.jswonemsme.com/.well-known/agent-card.json
  - status: 200
    url: https://www.jswonemsme.com/sitemap.xml
  - status: 200
    url: https://www.jswonemsme.com/llms.txt
  - status: 200
    url: https://github.com/JSWOne
  reason: no-developer-program
  state: none
created: '2026-08-23'
description: 'JSW One Platforms is the digital B2B arm of India''s JSW Group, operating a full-stack e-commerce and services platform for the country''s manufacturing and construction MSMEs. It runs four connected businesses on one technology stack: JSW One Commerce (jswonemsme.com), a multi-brand marketplace for TMT bars, mild/hot-rolled/cold-rolled and structural steel, coated steel, wire rods, cement and bitumen sourced from certified mills; JSW One Homes (jswonehomes.com), a turnkey home-construction service with digital project tracking across fifteen Indian cities; JSW One Finance, the NBFC arm providing digital credit lines, channel financing and invoice factoring to MSMEs and retailers; and private brands JSW One TMT and One Helix. The platform reported FY25 gross merchandise value of INR 12,567 crore across more than 84,000 registered MSMEs, and raised INR 575 crore in a 2025 round led by the State Bank of India. JSW One publishes no public developer program, API reference or machine-readable
  contract; its customer-facing surfaces are the web marketplace and the JSW One MSME mobile apps. It does publish a maintained llms.txt on both of its consumer properties, plus an explicit AI/LLM bot-access policy on JSW One Homes.'
image: https://internal-assets.jswonemsme.com/JSW_One_Logo_footer_3f248bc727/JSW_One_Logo_footer_3f248bc727.svg
layout: provider
modified: '2026-08-23'
name: JSW One
nav: Providers
network: true
overview: 'JSW One is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B Commerce, Marketplace, Construction, and Steel.


  JSW One''s developer surface includes support, engineering blog, and 16 more developer resources.'
plans:
- name: JSW One Plans Pricing
  plan_count: 0
  slug: jsw-one-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: JSW One Rate Limits
  slug: jsw-one-rate-limits
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.09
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 15.1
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
screenshot: https://apis.io/screenshots/jsw-one/jsw-one-2026-09-02T150003.png
security:
- kind: domain-security
  name: JSW One Domain Security
  slug: jsw-one-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: jsw-one
tags:
- Company
- B2B Commerce
- Marketplace
- Construction
- Steel
- Building Materials
- Manufacturing
- Supply Chain
- Embedded Finance
- MSME
- India
- E-Commerce
website: https://www.jswonemsme.com/
---
