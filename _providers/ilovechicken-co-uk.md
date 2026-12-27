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
- group: other
  href: https://artifacts.apis.io/ilovechicken-co-uk/hosts/ilovechicken-co-uk-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ilovechicken-co-uk-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ilovechicken-co-uk/security/ilovechicken-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ilovechicken-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ilovechicken.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://www.ilovechicken.co.uk/wp/index.php/blog/
- group: operate
  title: ''
  type: Contact
  url: https://www.ilovechicken.co.uk/wp/index.php/contact/
- group: company
  title: ''
  type: About
  url: https://www.ilovechicken.co.uk/wp/index.php/about-us/
coverage:
  checked: '2026-12-23'
  detail: iLoveChicken is a WordPress-built NFT and meme-token brand whose pages (home, about, blog, contact) and community app subdomains publish no API docs or contract; the only machine-readable surface on its hosts, the A2A card at api1.ilovechicken.co.uk, declares AlgoVoi as provider and api.algovoi.co.uk as endpoint, so it is credited to algovoi-co-uk, not here.
  evidence:
  - status: 200
    url: https://ilovechicken.co.uk/
  - status: 200
    url: https://www.ilovechicken.co.uk/wp/index.php/about-us/
  - status: 200
    url: https://api1.ilovechicken.co.uk/.well-known/agent-card.json
  - status: 404
    url: https://explore.ilovechicken.co.uk/openapi.json
  - status: 404
    url: https://governance.ilovechicken.co.uk/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: iLoveChicken (ilovechicken.co.uk) describes itself as a small digital brand at the intersection of NFTs, meme tokens and chicken-themed humour, building Algorand and XPR NFT collections and the iLC Nugget Algorand ASA meme token, with community web apps for bridging, exploring, referrals and governance. It runs no developer program of its own. This record was harvested from the A2A registry because the 'AlgoVoi Payment Agent' card is served from api1.ilovechicken.co.uk; that card names AlgoVoi (algovoi.co.uk) as its provider and api.algovoi.co.uk as its endpoint, so the agent belongs to AlgoVoi, which is profiled separately as algovoi-co-uk.
layout: provider
modified: '2026-12-23'
name: iLoveChicken
nav: Providers
network: true
overview: 'iLoveChicken is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, NFT, Cryptocurrency, Algorand, and Meme Tokens.


  iLoveChicken''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.99
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: iLoveChicken Domain Security
  slug: ilovechicken-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ilovechicken-co-uk
tags:
- Company
- NFT
- Cryptocurrency
- Algorand
- Meme Tokens
- Blockchain
website: https://ilovechicken.co.uk/
---
