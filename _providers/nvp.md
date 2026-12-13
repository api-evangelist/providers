---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - '{''url'': ''https://nvp.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.norwest.com/ — a different registrable domain (nvp.com -> norwest.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 0
common:
- group: company
  title: ''
  type: Blog
  url: https://www.norwest.com/resources/blog/
- group: company
  title: ''
  type: Website
  url: https://nvp.com
- group: company
  title: ''
  type: Website
  url: https://www.norwest.com
created: '2026-07-17'
description: 'nvp.com is not a distinct portfolio company: it redirects (HTTP 200 final) to www.norwest.com, the website of Norwest Venture Partners (NVP), the same venture capital firm listed as this stub''s backer. This entry was auto-created from a VC portfolio harvest where the abbreviation "NVP" was mistaken for a separate company. Norwest is a venture and growth-equity investment firm, not an API producer. Enrichment probing on 2026-07-20 found no public developer surface on either host: /developer, /developers, /api, /docs, /.well-known/security.txt, and /.well-known/openid-configuration all return 404, and there is no OpenAPI, SDK, MCP, or documentation to enrich. No artifacts were generated (no fabrication); the honest result is that this company has no API surface and duplicates the norwest-venture-partners network entry.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nvp.png
layout: provider
modified: '2026-10-06'
name: Nvp
nav: Providers
network: true
overview: 'Nvp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Capital, Finance, Investment, and Norwest Venture Partners.


  Nvp''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.74
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: never_enriched
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nvp/nvp-2026-08-07T185815.png
slug: nvp
tags:
- Company
- Venture Capital
- Finance
- Investment
- Norwest Venture Partners
website: https://nvp.com
---
