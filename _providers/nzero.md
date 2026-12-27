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
    agentic_access: derived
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
  score: 1.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: nZero Agentic Access
  operation_count: 3
  slug: nzero-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Platform API serves as an interface to interact with the nZero data lakes.
  name: Platform API
  slug: platform-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/nzero/agentic-access/nzero-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nzero-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nzero/rules/nzero-rules.yml
  title: ''
  type: Spectral
  url: rules/nzero-rules.yml
- group: design
  href: https://artifacts.apis.io/nzero/vocabulary/nzero-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nzero-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nzero/conformance/nzero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nzero-conformance.yml
- group: other
  href: https://artifacts.apis.io/nzero/hosts/nzero-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nzero-hosts.yml
- group: other
  href: https://artifacts.apis.io/nzero/vendors/nzero-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nzero-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://nzero.com/news/
- group: company
  title: ''
  type: Blog
  url: https://blog.nzero.com/
- group: auth
  href: https://artifacts.apis.io/nzero/security/nzero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nzero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nzero.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nzero.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nzero.com/wp-content/themes/theme-nzero/assets/downloads/1707423787-nzeroterms-of-service-for-website-7-14-23.pdf
- group: operate
  title: ''
  type: Contact
  url: https://nzero.com/contact-us/
created: '2026-12-17'
description: NZero provides AI‑powered energy optimization solutions for utilities, manufacturers, commercial real‑estate, data centers, and governments. Their platform collects utility data, runs peak‑cut analyses, and simulates retrofit projects to reduce energy consumption and carbon emissions. By leveraging advanced analytics and machine learning, NZero helps organizations achieve cost savings, improve data precision, and meet sustainability goals.
image: https://nzero.com/wp-content/themes/theme-nzero/assets/img/favicons/ogp.jpg
layout: provider
modified: '2026-12-17'
name: nZero
nav: Providers
network: true
overview: 'nZero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Artificial Intelligence, Sustainability, Optimization, and Utilities.


  The nZero catalog on APIs.io includes 1 Spectral governance ruleset.


  nZero''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: nZero API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: nzero-rules
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 13.2
      score: 10.7
      weight: 0.15
    base: 13.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.92
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: nZero Domain Security
  slug: nzero-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nzero
tags:
- Energy
- Artificial Intelligence
- Sustainability
- Optimization
- Utilities
- Commercial Real Estate
website: https://www.nzero.com
---
