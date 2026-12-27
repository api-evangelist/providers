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
  href: https://artifacts.apis.io/nevatech/hosts/nevatech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nevatech-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://nevatech.com/docs/Sentinet/6.5/articles/Release-Notes/index.html
- group: auth
  href: https://artifacts.apis.io/nevatech/security/nevatech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nevatech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nevatech.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nevatech.com/how-it-works/api-developer-portal
- group: docs
  title: ''
  type: APIReference
  url: https://nevatech.com/how-it-works/api-developer-portal
- group: start
  title: ''
  type: GettingStarted
  url: https://nevatech.com/free-trial
- group: operate
  title: ''
  type: Support
  url: https://nevatech.com/support
- group: company
  title: ''
  type: Blog
  url: https://nevatech.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nevatech.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/nevatech/privacy/nevatech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nevatech-privacy-policy.yml
created: '2026-10-21'
description: Nevatech provides a comprehensive API Management and Governance platform called Sentinet, offering tools for API authentication, security, monitoring, analytics, transformation, routing, version control, and lifecycle management. Their solutions support on‑premises, cloud, and hybrid deployments, enabling enterprises to discover, catalog, and secure APIs across the organization.
layout: provider
modified: '2026-10-21'
name: Nevatech
nav: Providers
network: true
overview: 'Nevatech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include API Management, Governance, Security, Integration, and Enterprise.


  Nevatech''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, and 5 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 15.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 44.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nevatech/nevatech-2026-11-03T140143.png
security:
- kind: domain-security
  name: Nevatech Domain Security
  slug: nevatech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nevatech
tags:
- API Management
- Governance
- Security
- Integration
- Enterprise
website: https://nevatech.com/
---
