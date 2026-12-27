---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.joinreal.com/about/'', ''status'': 301, ''note'': ''declared website redirects to https://onereal.com/about — a different registrable domain (joinreal.com -> onereal.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Blog
  url: https://onereal.com:443/pages/newsroom
- group: auth
  href: https://artifacts.apis.io/real/security/real-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/real-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinreal.com/about/
- group: company
  title: ''
  type: Website
  url: https://joinreal.com/
created: '2026-07-17'
description: Real is a company surfaced as a portfolio company of insight-partners, lightspeed-venture-partners and added to the API Evangelist network as a stub for enrichment. This profile is a lead awaiting the enrichment pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/real.png
layout: provider
modified: '2026-10-06'
name: Real
nav: Providers
network: true
overview: 'Real is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, and Payments.


  Real''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 1.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.4
      score: 1.8
      weight: 0.15
    base: 4.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.6
  coverage:
    artifact_dirs: 4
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
  previous_composite: 1.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/real/real-2026-09-02T153001.png
security:
- kind: domain-security
  name: Real Domain Security
  slug: real-domain-security
  summary_line: TLSv1.3 · DMARC
slug: real
tags:
- Company
- Fintech
- Banking
- Payments
website: https://www.joinreal.com/about/
---
