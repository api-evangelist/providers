---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.6
  scored_at: '2026-12-12'
api_count: 1
apis:
- baseURL_template: https://{node}
  baseurl_source: spec_template
  description: Net asset value per share feeds.
  name: Accountable NAV API
  slug: accountable-nav-api
- baseURL_template: https://{node}
  baseurl_source: spec_template
  description: Collateral and reserve breakdown feeds.
  name: Accountable Proof of Reserves API
  slug: accountable-proof-of-reserves-api
- baseURL_template: https://{node}
  baseurl_source: spec_template
  description: On-chain redemption rate feeds.
  name: Accountable Redemption API
  slug: accountable-redemption-api
artifact_total: 7
collections:
- collection_type: open
  name: Accountable / Proof of Reserves Feeds NAV API
  slug: open-accountable-nav-api
- collection_type: open
  name: Accountable NAV / Feeds Proof of Reserves API
  slug: open-accountable-proof-of-reserves-api
- collection_type: open
  name: Accountable NAV / Proof of Reserves Feeds Redemption API
  slug: open-accountable-redemption-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.accountable.capital/feed/
- group: company
  title: ''
  type: Website
  url: https://accountable.capital/
created: '2026-07-17'
description: 'Accountable is a company surfaced as a portfolio company of pantera-capital and added to the API Evangelist network as a stub for enrichment. Sector: crypto. This profile is a lead awaiting the enrichment pipeline.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/accountable.png
layout: provider
modified: '2026-10-06'
name: Accountable
nav: Providers
network: true
overview: 'Accountable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: NAV API, Proof of Reserves API, and Redemption API. Tagged areas include Company and Cryptocurrency.


  The Accountable catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Accountable API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: accountable-rules
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.53
  coverage:
    artifact_dirs: 22
    catalog_earned: 26.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 14.1
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance:
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/accountable/accountable-2026-10-11T092725.png
slug: accountable
tags:
- Company
- Cryptocurrency
website: https://accountable.capital/
---
