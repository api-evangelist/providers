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
  href: https://artifacts.apis.io/second-dinner/security/second-dinner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/second-dinner-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/second-dinner/llms/second-dinner-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/second-dinner-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.seconddinner.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seconddinner
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seconddinner.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.seconddinner.com/careers/
- group: other
  title: MARVEL SNAP
  type: Product
  url: https://www.marvelsnap.com/
- group: company
  title: ''
  type: Blog
  url: https://marvelsnap.com/news/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/second-dinner_stock/
- group: other
  href: https://artifacts.apis.io/second-dinner/privacy/second-dinner-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/second-dinner-privacy-policy.yml
coverage:
  checked: '2026-08-05'
  detail: Second Dinner ships consumer games only — MARVEL SNAP has a player web shop and a leaderboard page but no developer surface, and contract discovery across seconddinner.com, marvelsnap.com and shop.marvelsnap.com found no OpenAPI, no /.well-known/ document, no llms.txt, no /developers page, and no first-party package on npm, PyPI or NuGet; api.seconddinner.com and api.marvelsnap.com do not resolve in DNS.
  evidence:
  - status: 404
    url: https://marvelsnap.com/openapi.json
  - status: 404
    url: https://marvelsnap.com/developers
  - status: 404
    url: https://marvelsnap.com/.well-known/agent-card.json
  - status: 404
    url: https://shop.marvelsnap.com/.well-known/api-catalog
  - status: 403
    url: https://www.seconddinner.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: 'Second Dinner is an independent, remote-first video game studio headquartered in Irvine, California, founded in 2018 by a group of former Blizzard Hearthstone developers including Hamilton Chu, Ben Brode, Yong Woo, Jomaro Kindred and Michael Schweitzer. Its debut title, MARVEL SNAP, is a fast-paced digital collectible card game built in Unity that won Mobile Game of the Year at both The Game Awards and the DICE Awards along with an Apple Design Award, and the studio has since been reported to be building its next title on the Godot engine. Second Dinner raised a $100M Series B led by Griffin Gaming Partners in January 2024. The studio ships consumer games rather than developer platforms: it publishes no public API, SDK, developer portal, or machine-readable specification, and its public engineering footprint is a small GitHub organization of Unity build and test tooling forks.'
image: https://images.ctfassets.net/jgt5qzadk2ry/d1Hv9qzoyC47v1cIxEgDP/b7e1885f3299fc74d073ddfa206e7c93/ico-6.png
layout: provider
modified: '2026-08-05'
name: Second Dinner
nav: Providers
network: true
overview: 'Second Dinner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Games, Game Development, Gaming, and Entertainment.


  Second Dinner''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/second-dinner/second-dinner-2026-09-02T154651.png
security:
- kind: domain-security
  name: Second Dinner Domain Security
  slug: second-dinner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: second-dinner
tags:
- Company
- Video Games
- Game Development
- Gaming
- Entertainment
- Mobile Games
- Card Games
- Unity
website: https://www.seconddinner.com/
---
