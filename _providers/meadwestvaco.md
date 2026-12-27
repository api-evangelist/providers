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
  - '{''url'': ''https://www.westrock.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.smurfitwestrock.com/?redirect_source=westrock.com — a different registrable domain (westrock.com -> smurfitwestrock.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://www.smurfitwestrock.com/blog
- group: auth
  href: https://artifacts.apis.io/meadwestvaco/security/meadwestvaco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meadwestvaco-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/meadwestvaco
- group: company
  title: ''
  type: Website
  url: https://www.westrock.com
created: '2025-03-01'
description: MeadWestvaco was a global packaging company providing packaging solutions to many of the world's most-admired brands in the personal and beauty care, food, beverage, home and garden, and other industries. In 2015 MeadWestvaco merged with Rock-Tenn to form WestRock, and the MeadWestvaco brand has since been retired. No public APIs or developer resources are documented for the legacy MeadWestvaco entity or for its WestRock successor.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/meadwestvaco.png
layout: provider
modified: '2026-10-06'
name: MeadWestvaco
nav: Providers
network: true
overview: 'MeadWestvaco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Packaging, Manufacturing, and Consumer Goods.


  MeadWestvaco''s developer surface includes engineering blog and 3 more developer resources.'
press:
- date: ''
  title: Earnings Increase Expected for MeadWestvaco
  url: https://www.forbes.com/sites/narrativescience/2014/07/28/earnings-increase-expected-for-meadwestvaco/
- date: ''
  title: MeadWestVaco third-quarter earnings climb
  url: https://www.reuters.com/article/legal/government/meadwestvaco-third-quarter-earnings-climb-idUSWNAS8191/
- date: ''
  title: Press Releases Archives - Page 2 of 66 - NAM
  url: https://nam.org/series/press-releases/page/2/
- date: ''
  title: Meadwestvaco Making Minor Modifications to Machine at ...
  url: https://www.industrialinfo.com/news/article/meadwestvaco-making-minor-modifications-to-machine-at-kentucky-paper-mill--48968
- date: ''
  title: U.S. Supreme Court's Meadwestvaco Decision Adds to ...
  url: https://www.taxnotes.com/lr/resolve/tax-notes-state/u-s-supreme-courts-meadwestvaco-decision-adds-to-confusion-over-unitary-business-test/9sbj
random_paper: 3
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.46
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meadwestvaco/meadwestvaco-2026-08-07T172255.png
security:
- kind: domain-security
  name: MeadWestvaco Domain Security
  slug: meadwestvaco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meadwestvaco
tags:
- Packaging
- Manufacturing
- Consumer Goods
website: https://www.westrock.com
---
