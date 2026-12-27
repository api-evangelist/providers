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
- description: SupplyHive provides an enterprise supplier performance management platform with API access. No public contract discovered.
  name: SupplyHive API
  slug: supplyhive-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/supplyhive/hosts/supplyhive-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/supplyhive-hosts.yml
- group: other
  href: https://artifacts.apis.io/supplyhive/vendors/supplyhive-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/supplyhive-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.supplyhive.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/supplyhive
- group: auth
  href: https://artifacts.apis.io/supplyhive/security/supplyhive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supplyhive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supplyhive.com/
- group: docs
  title: ''
  type: Documentation
  url: https://supplyhive.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://supplyhive.com/api/
- group: company
  title: ''
  type: Blog
  url: https://supplyhive.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supplyhive.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supplyhive.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://supplyhive.com/contact/
created: '2026-12-22'
description: SupplyHive provides an enterprise supplier performance management platform that helps organizations streamline supplier scorecards, capture 360° feedback, and strengthen collaboration. The solution offers transparent supplier relationship management, risk assessment, and data-driven insights to improve supplier partnerships and drive growth.
layout: provider
modified: '2026-12-22'
name: SupplyHive
nav: Providers
network: true
overview: 'SupplyHive is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Supplier Management, Performance Management, Relationship Management, and Contract Management.


  SupplyHive''s developer surface includes documentation, API reference, engineering blog, support, and 8 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 44.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SupplyHive Domain Security
  slug: supplyhive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: supplyhive
tags:
- Supplier Management
- Performance Management
- Relationship Management
- Contract Management
website: https://supplyhive.com/
---
