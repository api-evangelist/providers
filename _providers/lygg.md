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
  href: https://artifacts.apis.io/lygg/hosts/lygg-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lygg-hosts.yml
- group: other
  href: https://artifacts.apis.io/lygg/vendors/lygg-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lygg-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lygg/security/lygg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lygg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lyggcorp.com/
- group: operate
  title: ''
  type: Contact
  url: https://lyggcorp.com/contact
coverage:
  checked: '2026-12-23'
  detail: Lygg is a skincare UVA-filter ingredient company whose JavaScript-rendered site (lyggcorp.com) renders only Home and Contact pages with no developer, docs or API links, and contract discovery on lyggcorp.com, www.lyggcorp.com and api.lyggcorp.com found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://lyggcorp.com/
  - status: 200
    url: https://lyggcorp.com/contact
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Lygg (Lygg Corporation, Palo Alto, CA) is a Y Combinator Winter 2021 skincare ingredient startup founded in 2020 that is building new anti-aging ingredients for skincare. The company says most skin aging is caused by UV light, mostly UVA, and that it has developed a patented, photostable and safe ingredient intended to substantially increase UVA protection beyond the few approved chemical filters available today. Lygg does not publish a public API, developer portal or documentation.
image: https://bookface-images.s3.amazonaws.com/small_logos/ad3874f6bb8a88d69390c4e1ea06a028d9d21835.png
layout: provider
modified: '2026-12-23'
name: Lygg
nav: Providers
network: true
overview: Lygg is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Anti-Aging, Beauty, and Cosmetic Ingredients.
random_paper: 35
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lygg Domain Security
  slug: lygg-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lygg
tags:
- Company
- Skincare
- Anti-Aging
- Beauty
- Cosmetic Ingredients
- Sun Protection
- Y Combinator
website: https://lyggcorp.com/
---
