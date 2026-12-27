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
api_count: 1
apis:
- description: Public API documentation is not publicly available; the website provides platform information but no machine‑readable contract.
  name: GetWhys API
  slug: getwhys-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/getwhys/vendors/getwhys-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getwhys-vendors.yml
- group: operate
  href: https://artifacts.apis.io/getwhys/changelog/getwhys-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getwhys-changelog.yml
- group: other
  href: https://artifacts.apis.io/getwhys/hosts/getwhys-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getwhys-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
- group: auth
  href: https://artifacts.apis.io/getwhys/security/getwhys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getwhys-domain-security.yml
coverage:
  checked: '2026-12-02'
  detail: The provider's website offers information but no publicly accessible OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.getwhys.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: GetWhys provides a platform that helps businesses collect and analyze customer feedback through surveys and questionnaires. The service enables creation of custom survey forms, distribution via multiple channels, and real‑time analytics dashboards. It targets product teams, marketers, and customer experience professionals seeking actionable insights to improve offerings and increase satisfaction.
layout: provider
modified: '2026-12-02'
name: GetWhys
nav: Providers
network: true
overview: 'GetWhys is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Feedback, Surveys, Analytics, and Customer Experience.


  GetWhys'' developer surface includes changelog and 4 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 5.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getwhys/getwhys-2026-12-08T212248.png
security:
- kind: domain-security
  name: GetWhys Domain Security
  slug: getwhys-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getwhys
tags:
- Company
- Feedback
- Surveys
- Analytics
- Customer Experience
website: https://www.nasdaqprivatemarket.com/
---
