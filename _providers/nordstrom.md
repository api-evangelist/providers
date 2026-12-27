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
  url: https://www.nordstrom.com/blog/
- group: auth
  href: https://artifacts.apis.io/nordstrom/security/nordstrom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nordstrom-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nordstrom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nordstrom
- group: company
  title: ''
  type: Website
  url: https://www.nordstrom.com
- group: company
  title: ''
  type: About
  url: https://www.nordstrom.com/browse/about
- group: company
  title: ''
  type: Careers
  url: https://careers.nordstrom.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.nordstrom.com/
- group: company
  title: ''
  type: Press
  url: https://press.nordstrom.com/
- group: operate
  title: ''
  type: Support
  url: https://www.nordstrom.com/browse/customer-service
created: '2026-03-21'
description: Nordstrom is a leading fashion retailer offering compelling clothing, shoes, and accessories for men, women, and children through Nordstrom and Nordstrom Rack stores and online. Nordstrom does not currently operate a public developer portal or expose general-purpose APIs to third-party developers; this repository captures the company profile and any future developer-facing artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nordstrom.png
layout: provider
modified: '2026-10-06'
name: Nordstrom
nav: Providers
network: true
overview: 'Nordstrom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Fashion, E-Commerce, and Fortune 500.


  Nordstrom''s developer surface includes engineering blog, support, and 8 more developer resources.'
press:
- date: ''
  title: Nordstrom Announces Investments In Digital Technology
  url: https://press.nordstrom.com/news-releases/news-release-details/nordstrom-announces-investments-digital-technology
- date: ''
  title: 'AI Meets Fashion: Redefining Retail Experiences at ...'
  url: https://brave.com/podcast/e57/
- date: ''
  title: In an AI world, Nordstrom is leaning into human care
  url: https://www.customerexperiencedive.com/news/ai-nordstrom-dedication-human-care/804769/
- date: ''
  title: Nordstrom leverages generative AI for holiday app refresh
  url: https://www.retaildive.com/news/nordstrom-generative-ai-holiday-app-refresh/732977/
- date: ''
  title: Nordstrom refreshes its app with more editorial content, ...
  url: https://www.chiefmarketer.com/nordstrom-refreshes-its-app-with-more-editorial-content-generative-ai/
random_paper: 0
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.36
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 41.1
    operational_transparency: 4.8
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nordstrom/nordstrom-2026-06-20T190406.png
security:
- kind: domain-security
  name: Nordstrom Domain Security
  slug: nordstrom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nordstrom
tags:
- Retail
- Fashion
- E-Commerce
- Fortune 500
website: https://www.nordstrom.com
---
