---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/k9-ventures/security/k9-ventures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/k9-ventures-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.k9ventures.com
- group: company
  title: ''
  type: About
  url: https://www.k9ventures.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.k9ventures.com/blog/
- group: other
  title: ''
  type: Team
  url: https://www.k9ventures.com/team/
- group: other
  title: ''
  type: Portfolio
  url: https://www.k9ventures.com/startups/
- group: company
  title: ''
  type: Twitter
  url: https://www.twitter.com/k9ventures
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/k9-ventures
- group: agent
  href: https://artifacts.apis.io/k9-ventures/llms/k9-ventures-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/k9-ventures-llms.txt
created: '2026-07-17'
description: K9 Ventures is a technology-focused Pre-Seed venture capital fund based in Palo Alto, California, founded by Manu Kumar (its "Chief Firestarter"). The firm provides the first institutional capital to companies at "frighteningly early" stages, backing new core technologies, technology platforms, and new markets rather than following a fixed sector thesis. K9 makes only a handful of concentrated investments each year, favoring teams building something genuinely new. Notable past portfolio companies include Twilio, Lytro, CrowdFlower, and DNAnexus. This profile was surfaced as a portfolio company of Foundry Group and added to the API Evangelist network; K9 Ventures does not publish a public API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/k9-ventures.png
layout: provider
modified: '2026-07-19'
name: K9 Ventures
nav: Providers
network: true
overview: 'K9 Ventures is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Capital, Pre-Seed, Early Stage, and Startup Investing.


  K9 Ventures'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.9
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.9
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
screenshot: https://apis.io/screenshots/k9-ventures/k9-ventures-2026-07-25T223354.png
security:
- kind: domain-security
  name: K9 Ventures Domain Security
  slug: k9-ventures-domain-security
  summary_line: TLSv1.3 · DMARC
slug: k9-ventures
tags:
- Company
- Venture Capital
- Pre-Seed
- Early Stage
- Startup Investing
- Deep Tech
- Palo Alto
website: https://www.k9ventures.com
---
