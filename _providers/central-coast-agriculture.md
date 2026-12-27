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
  href: https://artifacts.apis.io/central-coast-agriculture/security/central-coast-agriculture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/central-coast-agriculture-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ccagriculture.com/
- group: company
  title: ''
  type: About
  url: https://www.ccagriculture.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.ccagriculture.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ccagriculture.com/privacy-policy
- group: other
  title: ''
  type: Brand
  url: https://rawgarden.farm/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/centralcoastagriculturellc
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/central-coast-agriculture_stock/
- group: other
  href: https://artifacts.apis.io/central-coast-agriculture/privacy/central-coast-agriculture-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/central-coast-agriculture-privacy-policy.yml
coverage:
  checked: '2026-08-09'
  detail: Central Coast Agriculture is a cannabis farm and CPG manufacturer whose corporate site is seven static pages (about, farming, genetics, brand guidelines, contact, privacy) with no developer section; ccagriculture.com answers HTTP 200 to /openapi.json, /graphql and every /.well-known/* path only because it serves its homepage as a catch-all — byte-identical to a control path — while the Raw Garden brand host genuinely 404s all of them.
  evidence:
  - status: 200
    url: https://www.ccagriculture.com/
  - status: 200
    url: https://www.ccagriculture.com/bogus-control-xyz
  - status: 200
    url: https://www.ccagriculture.com/openapi.json
  - status: 404
    url: https://rawgarden.farm/openapi.json
  - status: 404
    url: https://rawgarden.farm/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/Central-Coast-Agriculture
  reason: not-a-software-company
  state: none
created: '2026-08-09'
description: 'Central Coast Agriculture, Inc. (CCA) is a vertically integrated California cannabis cultivator and manufacturer headquartered in the Santa Ynez Valley north of Santa Barbara, best known for its Raw Garden brand of fresh-frozen concentrates, vapes and infused pre-rolls. The company describes itself as a progressive farm focused on utilizing science and sustainability to grow quality, modern crops, and operates its own farming, genetics/breeding and extraction programs. It is a physical agricultural and consumer-packaged-goods business: it publishes a corporate site, a consumer brand site and a wholesale ordering page, but no public API, developer portal, SDK or machine-readable specification of any kind.'
image: https://www.ccagriculture.com/files/mask-group-622x_53254.png
layout: provider
modified: '2026-08-09'
name: Central Coast Agriculture
nav: Providers
network: true
overview: Central Coast Agriculture is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Cannabis, Farming, and Consumer Packaged Goods.
random_paper: 4
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.0
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.0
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
screenshot: https://apis.io/screenshots/central-coast-agriculture/central-coast-agriculture-2026-09-02T145024.png
security:
- kind: domain-security
  name: Central Coast Agriculture Domain Security
  slug: central-coast-agriculture-domain-security
  summary_line: TLSv1.3 · DMARC
slug: central-coast-agriculture
tags:
- Company
- Agriculture
- Cannabis
- Farming
- Consumer Packaged Goods
- Manufacturing
- California
website: https://www.ccagriculture.com/
---
