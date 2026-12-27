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
- group: auth
  href: https://artifacts.apis.io/razor-group/security/razor-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/razor-group-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/razor-group/llms/razor-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/razor-group-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.razor-group.com/
- group: company
  title: ''
  type: Blog
  url: https://www.razor-group.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/razor-group
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.razor-group.com/privacy-policy
- group: other
  title: ''
  type: Imprint
  url: https://www.razor-group.com/imprint
- group: operate
  title: ''
  type: Contact
  url: https://www.razor-group.com/contact-us
- group: company
  title: ''
  type: About
  url: https://www.razor-group.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.razor-group.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://de.linkedin.com/company/razor-brands
- group: company
  title: ''
  type: Twitter
  url: https://mobile.twitter.com/razorgroup
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/razor-group_stock/
coverage:
  checked: '2026-08-05'
  detail: razor-group.com is a Webflow marketing site with no developer section of any kind, and the only two API endpoints Razor operates are private — api.razor-group.com resolves in DNS but refuses public TCP connections on 443 and 80, and the internal "Ava" operator portal fronts an AWS API Gateway that answers MissingAuthenticationToken to anonymous callers.
  evidence:
  - status: 404
    url: https://www.razor-group.com/openapi.json
  - status: 404
    url: https://www.razor-group.com/.well-known/agent-card.json
  - status: 404
    url: https://www.razor-group.com/llms.txt
  - status: 403
    url: https://portal.razor-group.com/api/health
  - status: 0
    url: https://api.razor-group.com/
  - status: 200
    url: https://api.github.com/orgs/razor-group/repos
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: 'Razor Group (Whele LLC) is a Berlin- and Boston-headquartered consumer goods holding company that acquires, consolidates and scales profitable e-commerce brands selling on Amazon FBA, Walmart, Target, Chewy and other online marketplaces. Founded in 2020, the company has raised over $1 billion, employs 450+ people across five offices in Europe, North America and Asia, and operates more than 40,000 SKUs across brands including GymKeg, POWRX, Tranquil Spa and Porto Vino. In August 2025 Razor merged with Infinite Commerce to form the largest consolidator in the FBA aggregator space, operating a unified internal technology platform for demand forecasting, pricing and advertising. Razor Group is a buyer and operator of physical consumer products, not a software vendor: it publishes no public API, SDK, webhook surface or developer portal.'
image: https://cdn.prod.website-files.com/659bd12259ec13f287424e42/659bd12259ec13f28742502c_razor%20logo-blu-01.svg
layout: provider
modified: '2026-08-05'
name: Razor Group
nav: Providers
network: true
overview: 'Razor Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Consumer Goods, Marketplace, and Retail.


  Razor Group''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
    - north-america
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/razor-group/razor-group-2026-09-02T152932.png
security:
- kind: domain-security
  name: Razor Group Domain Security
  slug: razor-group-domain-security
  summary_line: DMARC
slug: razor-group
tags:
- Company
- E-Commerce
- Consumer Goods
- Marketplace
- Retail
- Amazon FBA
- Aggregator
- Brand Acquisition
- Germany
website: https://www.razor-group.com/
---
