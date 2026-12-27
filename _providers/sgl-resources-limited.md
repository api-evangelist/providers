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
  href: https://artifacts.apis.io/sgl-resources-limited/hosts/sgl-resources-limited-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sgl-resources-limited-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sgligis.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sgligis.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.sgligis.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.sgligis.com/blog/
- group: auth
  href: https://artifacts.apis.io/sgl-resources-limited/security/sgl-resources-limited-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sgl-resources-limited-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sgligis.com/
- group: commercial
  href: https://artifacts.apis.io/sgl-resources-limited/terms/sgl-resources-limited-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sgl-resources-limited-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sgl-resources-limited/privacy/sgl-resources-limited-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sgl-resources-limited-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sgl-resources-limited/eligibility/sgl-resources-limited-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sgl-resources-limited-eligibility.yml
coverage:
  checked: '2026-10-23'
  detail: The provider's website serves only HTML pages with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.sgligis.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-23'
description: SGL Resources Limited provides GIS mapping, image processing, and CAD software solutions for various industries. Their platform enables visualization, analysis, and management of geospatial data, supporting smart city initiatives, environmental monitoring, and infrastructure planning. The company offers desktop and server-based applications, integrating GIS data with CAD tools to enhance design workflows and decision-making processes.
layout: provider
modified: '2026-10-23'
name: SGL Resources Limited
nav: Providers
network: true
overview: 'SGL Resources Limited is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GIS, Mapping, CAD, and Software.


  SGL Resources Limited''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sgl-resources-limited/sgl-resources-limited-2026-11-03T143103.png
security:
- kind: domain-security
  name: SGL Resources Limited Domain Security
  slug: sgl-resources-limited-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sgl-resources-limited
tags:
- Company
- GIS
- Mapping
- CAD
- Software
website: https://www.sgligis.com/
---
