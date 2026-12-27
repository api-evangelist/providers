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
  href: https://artifacts.apis.io/delineate/hosts/delineate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/delineate-hosts.yml
- group: other
  href: https://artifacts.apis.io/delineate/vendors/delineate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/delineate-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.delineate.pro/
- group: auth
  href: https://artifacts.apis.io/delineate/security/delineate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delineate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://delineate.pro/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/delineate-pro/
created: '2026-12-15'
description: Delineate (Y Combinator Winter 2025, Boston) builds AI agents for biopharma that extract quantitative data from research papers, patents and the figures and plots inside them, and builds models from the totality of available evidence in any therapeutic area so that drug development, regulatory and commercial teams can act on quantitative evidence faster. Its tagline is "Quantitative evidence for consequential decisions." No public API, developer documentation or developer portal was found on its site.
image: https://delineate.pro/landing/logo.svg
layout: provider
modified: '2026-12-15'
name: Delineate
nav: Providers
network: true
overview: 'Delineate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Life Sciences, Artificial Intelligence, and Clinical Trials.


  Delineate''s developer surface includes documentation and 5 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Delineate Domain Security
  slug: delineate-domain-security
  summary_line: TLSv1.3 · HSTS
slug: delineate
tags:
- Company
- Biopharma
- Life Sciences
- Artificial Intelligence
- Clinical Trials
- Data Extraction
- Drug Development
website: https://delineate.pro/
---
