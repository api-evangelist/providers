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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/krafton-game-union/llms/krafton-game-union-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/krafton-game-union-llms.txt
- group: agent
  href: https://artifacts.apis.io/krafton-game-union/well-known/krafton-game-union-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/krafton-game-union-well-known.yml
- group: other
  href: https://artifacts.apis.io/krafton-game-union/hosts/krafton-game-union-hosts.yml
  title: ''
  type: Hosts
  url: hosts/krafton-game-union-hosts.yml
- group: other
  href: https://artifacts.apis.io/krafton-game-union/vendors/krafton-game-union-vendors.yml
  title: ''
  type: Vendors
  url: vendors/krafton-game-union-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.krafton.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/krafton-game-union/security/krafton-game-union-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/krafton-game-union-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://krafton.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.krafton.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.krafton.com/
- group: operate
  title: ''
  type: Support
  url: https://support.krafton.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.krafton.com/en/privacy-policy/
- group: other
  title: ''
  type: Image
  url: https://www.krafton.com/wp-content/uploads/2026/02/KRAFTON_Main_OG.jpg
coverage:
  checked: '2026-12-05'
  detail: Developer portal pages are rendered HTML with JavaScript and no machine‑readable OpenAPI, AsyncAPI, GraphQL or MCP spec was found.
  evidence:
  - status: 200
    url: https://developers.krafton.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Krafton is a South Korean video game holding company best known for publishing popular titles such as PLAYERUNKNOWN'S BATTLEGROUNDS (PUBG) and TERA. The company operates multiple development studios, including Bluehole Studio, Striking Distance Studios, and others, creating games across PC, console, and mobile platforms. Krafton focuses on delivering immersive gaming experiences, supporting live services, and fostering a global player community. Its corporate website provides information on its portfolio, corporate governance, investor relations, and career opportunities.
image: https://www.krafton.com/wp-content/uploads/2026/02/KRAFTON_Main_OG.jpg
layout: provider
modified: '2026-12-05'
name: Krafton
nav: Providers
network: true
overview: 'Krafton is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Video Games, South Korea, and Holding Company.


  Krafton''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 11.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.59
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/krafton-game-union/krafton-game-union-2026-12-08T223437.png
security:
- kind: domain-security
  name: Krafton Domain Security
  slug: krafton-game-union-domain-security
  summary_line: TLSv1.3 · DMARC
slug: krafton-game-union
tags:
- Company
- Gaming
- Video Games
- South Korea
- Holding Company
website: https://krafton.com/
---
