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
api_count: 1
apis:
- description: Partner integration hub providing access to Nationwide services
  name: Nationwide API
  slug: nationwide-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/nationwide/hosts/nationwide-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nationwide-hosts.yml
- group: build
  href: https://artifacts.apis.io/nationwide/integrations/nationwide-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nationwide-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nationwide/vendors/nationwide-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nationwide-vendors.yml
- group: build
  href: https://artifacts.apis.io/nationwide/packages/nationwide-packages.yml
  title: ''
  type: SDKs
  url: packages/nationwide-packages.yml
- group: build
  href: https://artifacts.apis.io/nationwide/packages/nationwide-packages.yml
  title: ''
  type: Packages
  url: packages/nationwide-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nationwide.com/personal/about-us/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nationwide.com/personal/privacy-security/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nationwide.com/business/solutions-center/management/pricing-strategies
- group: company
  title: ''
  type: Newsroom
  url: https://www.nationwide.com/excessandsurplus/rart/news/
- group: start
  title: ''
  type: Login
  url: https://www.nationwide.com/business/agribusiness/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.nationwide.com/business/solutions-center/management/payroll-advice
- group: start
  title: ''
  type: GettingStarted
  url: https://www.nationwide.com/financial-professionals/products/annuities/working-with-nationwide-annuities/pages/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.nationwide.com/
- group: auth
  href: https://artifacts.apis.io/nationwide/security/nationwide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nationwide-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nationwide
- group: company
  title: ''
  type: Website
  url: https://www.nationwide.com
- group: company
  title: ''
  type: About
  url: https://www.nationwide.com/personal/about-us
- group: company
  title: ''
  type: Blog
  url: https://blog.nationwide.com
coverage:
  checked: '2026-12-20'
  detail: Developer portal renders via JavaScript, no machine‑readable spec discovered
  evidence:
  - status: 403
    url: https://developer.nationwide.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-21'
description: Nationwide Mutual Insurance Company is a Fortune 100 American mutual insurance and financial services company providing auto, home, life, business, and retirement products. It offers a wide range of insurance and financial solutions to individuals and businesses across the United States. This repository captures the APIs, developer tools, and machine-readable artifacts for Nationwide, supporting developers in integrating insurance services, policy management, claims processing, and financial product offerings.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nationwide.png
layout: provider
modified: '2026-05-02'
name: Nationwide Mutual Insurance Company
nav: Providers
network: true
overview: 'Nationwide Mutual Insurance Company is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Financial Services, Fortune 500, Auto Insurance, and Home Insurance.


  Nationwide Mutual Insurance Company''s developer surface includes pricing, getting-started guide, documentation, engineering blog, and 14 more developer resources.'
press:
- date: ''
  title: White House Releases AI Framework to Govern Tech for ...
  url: https://netchoice.org/white-house-releases-ai-framework-to-govern-tech-for-americans-nationwide/
- date: ''
  title: Nationwide plans three-year $300 million AI investment
  url: https://www.repairerdrivennews.com/2025/11/05/nationwide-plans-three-year-300-million-ai-investment-fio-reports-on-ai-trends/
- date: ''
  title: NSF Launches AI-Ready America Initiative With ...
  url: https://www.meritalk.com/articles/nsf-launches-ai-ready-america-initiative-with-nationwide-hub-funding/
- date: ''
  title: Nationwide to spend $1.5B on tech including AI >> See the ...
  url: https://www.facebook.com/ColumbusBusinessFirst/posts/nationwide-to-spend-15b-on-tech-including-ai-see-the-full-article-below-%EF%B8%8F/1429812245821039/
- date: ''
  title: Nationwide announces $1.5 billion investment to accelerate ...
  url: https://news.nationwide.com/nationwide-announces-15-billion-investment-to-accelerate-technology-ai/
random_paper: 34
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 19.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.32
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 15.1
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nationwide/nationwide-2026-06-20T190053.png
security:
- kind: domain-security
  name: Nationwide Mutual Insurance Company Domain Security
  slug: nationwide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nationwide
tags:
- Insurance
- Financial Services
- Fortune 500
- Auto Insurance
- Home Insurance
website: https://www.nationwide.com
---
