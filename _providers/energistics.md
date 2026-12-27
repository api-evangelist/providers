---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/energistics/changelog/energistics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/energistics-changelog.yml
- group: auth
  href: https://artifacts.apis.io/energistics/authentication/energistics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/energistics-authentication.yml
- group: other
  href: https://artifacts.apis.io/energistics/hosts/energistics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/energistics-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://energistics.org/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://energistics.org/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://energistics.org/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.energistics.org/RESQML/RESQML_TOPICS/RESQML-000-230-0-C-sv2010.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.energistics.org/
- group: auth
  href: https://artifacts.apis.io/energistics/security/energistics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/energistics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.energistics.org
- group: commercial
  href: https://artifacts.apis.io/energistics/terms/energistics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/energistics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/energistics/privacy/energistics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/energistics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/energistics/eligibility/energistics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/energistics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/energistics/data-license/energistics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/energistics-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://www.energistics.org
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: Energistics is a global, non‑profit consortium that develops, manages, and promotes data transfer standards for the energy industry. It provides standards such as WITSML, RESQML, PRODML, ETP, PWLS, and UOM to operators, service companies, technology providers, and regulatory agencies for data interoperability and integration across upstream workflows.
layout: provider
modified: '2026-10-23'
name: Energistics
nav: Providers
network: true
overview: 'Energistics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data Standards, Energy Industry, Oil and Gas, Non‑profit Consortium, and Data Interoperability.


  Energistics'' developer surface includes changelog, authentication, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 13.2
      score: 12.8
      weight: 0.15
    base: 18.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.92
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 46.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/energistics/energistics-2026-11-03T131520.png
security:
- kind: authentication
  name: Energistics Authentication
  slug: energistics-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Energistics Domain Security
  slug: energistics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: energistics
tags:
- Data Standards
- Energy Industry
- Oil and Gas
- Non‑profit Consortium
- Data Interoperability
- Technical Standards
website: http://www.energistics.org
---
