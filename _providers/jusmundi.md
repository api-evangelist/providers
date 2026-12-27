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
- description: API for accessing legal intelligence data such as court decisions and arbitration awards. Documentation is listed under the Developers page, but requires authentication to view the spec.
  name: Jus Mundi API
  slug: jus-mundi-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/jusmundi/well-known/jusmundi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jusmundi-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.jusmundi.com/
- group: other
  href: https://artifacts.apis.io/jusmundi/hosts/jusmundi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jusmundi-hosts.yml
- group: other
  href: https://artifacts.apis.io/jusmundi/vendors/jusmundi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jusmundi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jusmundi/security/jusmundi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jusmundi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jusmundi/security/jusmundi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jusmundi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jusmundi.com
- group: docs
  title: ''
  type: Documentation
  url: https://jusmundi.com/en/developers
- group: docs
  title: ''
  type: APIReference
  url: https://jusmundi.com/en/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://jusmundi.com/en/developers
- group: operate
  title: ''
  type: Support
  url: https://jusmundi.com/en/contact
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://jusmundi.com/mcp
  - status: 403
    url: https://jusmundi.com
  - status: 403
    url: https://equityzen.com/company/jusmundi
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Jusmundi provides a comprehensive legal intelligence platform that aggregates and curates global court decisions, arbitration awards, and legal documents. Their services enable law firms, corporations, and researchers to search, analyze, and monitor legal information across jurisdictions, supporting due diligence, case strategy, and compliance. The platform offers AI‑enhanced search, custom alerts, and integration APIs for seamless workflow automation.
layout: provider
modified: '2026-12-05'
name: Jusmundi
nav: Providers
network: true
overview: 'Jusmundi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Data Analytics, Artificial Intelligence, and Research.


  Jusmundi''s developer surface includes documentation, API reference, getting-started guide, support, and 7 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 13.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 32.6
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jusmundi Domain Security
  slug: jusmundi-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Jusmundi Trust Center
  slug: jusmundi-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: jusmundi
tags:
- Legal Tech
- Data Analytics
- Artificial Intelligence
- Research
website: https://jusmundi.com
---
