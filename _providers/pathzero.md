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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://pathzero.com/trust
- group: other
  href: https://artifacts.apis.io/pathzero/hosts/pathzero-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pathzero-hosts.yml
- group: other
  href: https://artifacts.apis.io/pathzero/vendors/pathzero-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pathzero-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pathzero.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pathzero.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pathzero.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pathzero
- group: auth
  href: https://artifacts.apis.io/pathzero/security/pathzero-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pathzero-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pathzero/security/pathzero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pathzero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pathzero.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://docs.pathzero.com/mcp
  - status: 200
    url: https://pathzero.com
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Pathzero provides a platform that aggregates and standardizes climate‑related portfolio data, enabling investors and asset managers to assess and report on the environmental impact of their holdings. The service offers APIs for accessing emissions metrics, climate risk scores, and scenario analysis tools, helping firms meet regulatory requirements and sustainability goals. By consolidating data from multiple sources, Pathzero simplifies the workflow for climate‑focused financial analysis and reporting.
image: https://pathzero.com/_og/s/o_c9e9b78f3322d630.png
layout: provider
modified: '2026-12-18'
name: Pathzero
nav: Providers
network: true
overview: 'Pathzero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Finance, and Data.


  Pathzero''s developer surface includes documentation and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 12.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.75
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pathzero Domain Security
  slug: pathzero-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Pathzero Trust Center
  slug: pathzero-trust-center
  summary_line: SOC 2, ISO 27001
slug: pathzero
tags:
- Company
- Climate
- Finance
- Data
website: https://pathzero.com
---
