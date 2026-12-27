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
- description: API documentation is available at https://openexc.com/docs/; however no machine‑readable contract (OpenAPI/AsyncAPI/GraphQL) was found despite probing common spec endpoints.
  name: OpenExchange API
  slug: openexchange-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/openexchange/conformance/openexchange-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openexchange-conformance.yml
- group: other
  href: https://artifacts.apis.io/openexchange/hosts/openexchange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openexchange-hosts.yml
- group: other
  href: https://artifacts.apis.io/openexchange/vendors/openexchange-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openexchange-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://openexc.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/openexchange/security/openexchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openexchange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openexc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://openexc.com/docs/
- group: operate
  title: ''
  type: Support
  url: https://help.openexc.com/support/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openexc.com/terms-of-service-zoom/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openexc.com/privacy-policy/
created: '2026-12-17'
description: OpenExchange provides a cloud‑based platform that enables companies to create, manage, and deliver virtual events, investor communications, and corporate storytelling experiences. The service integrates with Zoom and other video solutions, offering tools for earnings re‑imagining, virtual town halls, and hybrid conferences. OpenExchange serves financial institutions, asset managers, and enterprises seeking immersive digital engagement, with a focus on secure, scalable event delivery and analytics.
layout: provider
modified: '2026-12-17'
name: OpenExchange
nav: Providers
network: true
overview: 'OpenExchange is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Events, Investor Relations, Software-as-a-Service, and Fintech.


  OpenExchange''s developer surface includes documentation, support, and 9 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 14.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.29
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenExchange Domain Security
  slug: openexchange-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openexchange
tags:
- Company
- Virtual Events
- Investor Relations
- Software-as-a-Service
- Fintech
website: https://openexc.com/
---
