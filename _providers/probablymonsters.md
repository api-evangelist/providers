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
  href: https://artifacts.apis.io/probablymonsters/security/probablymonsters-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/probablymonsters-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.probablymonsters.com/
- group: operate
  title: ''
  type: Support
  url: https://support.probablymonsters.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.probablymonsters.com/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.probablymonsters.com/en/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ProbablyMonsters
- group: commercial
  href: https://artifacts.apis.io/probablymonsters/terms/probablymonsters-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/probablymonsters-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/probablymonsters/privacy/probablymonsters-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/probablymonsters-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/probablymonsters/eligibility/probablymonsters-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/probablymonsters-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/probablymonsters/ai-preferences/probablymonsters-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/probablymonsters-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/probablymonsters/data-license/probablymonsters-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/probablymonsters-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: ProbablyMonsters ships finished console and PC games to players and nothing else — its entire public site is About, Careers, News and four game pages, its GitHub organization has zero public repositories, api/developer/docs subdomains do not resolve, and every contract-discovery path (/openapi.json, /swagger.json, /graphql, /llms.txt, /.well-known/*) returns a real 404 on the corporate host.
  evidence:
  - status: 404
    url: https://www.probablymonsters.com/openapi.json
  - status: 404
    url: https://www.probablymonsters.com/llms.txt
  - status: 404
    url: https://www.probablymonsters.com/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/ProbablyMonsters/repos
  - status: 200
    url: https://www.probablymonsters.com/en/about/
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'ProbablyMonsters Inc. is an independent video game company headquartered in Bellevue, Washington, with a second location in Fort Worth, Texas. Founded in 2016 by former Bungie CEO Harold Ryan, it operates as a parent company that founds, funds and incubates development teams building AAA and AA interactive entertainment — publishing titles including Crimson Moon, Storm Lancers, IRE: A Prologue and Nekome. ProbablyMonsters sells finished games to players through console and PC storefronts; it is not a platform or developer-tools business. It publishes no developer program, no public API, no SDK and no machine-readable API description, and its GitHub organization carries zero public repositories. This profile records that absence with the probes behind it.'
image: https://www.probablymonsters.com/probablymonsters-meta-primary.jpg
layout: provider
modified: '2026-08-26'
name: ProbablyMonsters
nav: Providers
network: true
overview: 'ProbablyMonsters is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Games, Game Development, Game Studios, and Entertainment.


  ProbablyMonsters'' developer surface includes support and 10 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.9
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
screenshot: https://apis.io/screenshots/probablymonsters/probablymonsters-2026-09-02T152102.png
security:
- kind: domain-security
  name: ProbablyMonsters Domain Security
  slug: probablymonsters-domain-security
  summary_line: TLSv1.3 · DMARC
slug: probablymonsters
tags:
- Company
- Video Games
- Game Development
- Game Studios
- Entertainment
- Media
website: https://www.probablymonsters.com/
---
