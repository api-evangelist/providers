---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://hellorelish.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.DropCatch.com/domain/hellorelish.com — a different registrable domain (hellorelish.com -> dropcatch.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://hellorelish.com/articles/
- group: auth
  href: https://artifacts.apis.io/relish/security/relish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relish-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hellorelish.com
created: '2026-07-17'
description: Relish is a consumer product operated at hellorelish.com and backed by Bullpen Capital, added to the API Evangelist network as a venture-portfolio lead. Live enrichment probing found the marketing site sitting behind a bot/captcha challenge and marked noindex, with no developer, API, or documentation subdomains resolving, no first-party GitHub organization, no published SDK packages, and no machine-readable well-known files. No public API surface was discovered during enrichment; the only verified technical artifact is a domain-security posture probe (TLS 1.3, SPF and DMARC present, no HSTS/DNSSEC/CAA records).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/relish.png
layout: provider
modified: '2026-10-06'
name: Relish
nav: Providers
network: true
overview: 'Relish is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, and Bullpen Capital.


  Relish''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 2.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.13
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
  previous_composite: 2.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/relish/relish-2026-09-02T153328.png
security:
- kind: domain-security
  name: Relish Domain Security
  slug: relish-domain-security
  summary_line: TLSv1.3
slug: relish
tags:
- Company
- Consumer
- Bullpen Capital
website: https://hellorelish.com
---
