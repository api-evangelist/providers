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
  href: https://artifacts.apis.io/xain-io/hosts/xain-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xain-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/xain-io/security/xain-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xain-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.noxtua.com/
coverage:
  checked: '2026-12-24'
  detail: 'The Xayn brand was absorbed by its own rename to Noxtua SE: xain.io 301-redirects to xayn.com, which serves a plain-text "404 page not found" on every path, so nothing remains under the Xayn name.'
  evidence:
  - status: 301
    url: https://xain.io/
  - status: 404
    url: https://xayn.com/
  - status: 404
    url: https://www.xayn.com/
  - status: 200
    url: https://www.noxtua.com/news/press-releases/series-b-noxtua-raises-80-million-euro
  reason: defunct
  state: none
created: '2026-12-24'
description: Xayn was a Berlin AI company founded in 2017 from privacy-first AI research at Oxford University and Imperial College London, known for its privacy-preserving news and search apps and later for the legal AI Noxtua built with the law firm CMS. In April 2025 the company announced its rebranding from Xayn AG to Noxtua SE; its original xain.io domain now redirects to xayn.com, which answers 404 on every path, and no developer program, public API or machine-readable contract was found under the Xayn name.
layout: provider
modified: '2026-12-24'
name: Xayn
nav: Providers
network: true
overview: Xayn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Legal Tech, Privacy, and Germany.
random_paper: 13
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.51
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
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xayn Domain Security
  slug: xain-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xain-io
tags:
- Company
- Artificial Intelligence
- Legal Tech
- Privacy
- Germany
- Rebranded
website: https://www.noxtua.com/
---
