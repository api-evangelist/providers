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
  href: https://artifacts.apis.io/geowealth/hosts/geowealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geowealth-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.geowealth.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.geowealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.geowealth.com/
- group: auth
  href: https://artifacts.apis.io/geowealth/security/geowealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geowealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geowealth.com
coverage:
  checked: '2026-12-02'
  detail: No public API documentation or machine‑readable contract was found on geowealth.com.
  evidence:
  - status: 404
    url: https://geowealth.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: GeoWealth provides an asset management platform for financial advisors, integrating technology, portfolio management, and back‑office services into a single solution. The platform enables registered investment advisors to streamline operations, improve client relationships, and access tools such as portfolio solutions, advisor training, and insights. GeoWealth serves a broad range of advisors and partners, offering demos, pricing proposals, and comprehensive support.
image: https://geowealth.com/wp-content/uploads/2024/04/GeoWealth-Social.png
layout: provider
modified: '2026-12-02'
name: Geowealth
nav: Providers
network: true
overview: 'Geowealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Asset Management, Turnkey Asset Management Platform, Advisor Technology, Portfolio Solutions, and Services & Support.


  Geowealth''s developer surface includes engineering blog, documentation, and 4 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.16
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geowealth/geowealth-2026-12-08T211846.png
security:
- kind: domain-security
  name: Geowealth Domain Security
  slug: geowealth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: geowealth
tags:
- Asset Management
- Turnkey Asset Management Platform
- Advisor Technology
- Portfolio Solutions
- Services & Support
- Financial Technology
website: https://geowealth.com
---
