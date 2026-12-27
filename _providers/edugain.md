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
- description: eduGAIN provides federation services for research and education institutions.
  name: eduGAIN API
  slug: edugain-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/edugain/hosts/edugain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edugain-hosts.yml
- group: other
  href: https://artifacts.apis.io/edugain/vendors/edugain-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edugain-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://technical.edugain.org/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edugain.org/privacy/
- group: auth
  href: https://artifacts.apis.io/edugain/security/edugain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edugain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edugain.org/
- group: other
  href: https://artifacts.apis.io/edugain/privacy/edugain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edugain-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://edugain.org/
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: eduGAIN provides a federated identity service that enables simple, secure single‑sign‑on access to thousands of educational services worldwide. It connects over 80 participant federations and more than 10,000 identity and service providers, allowing students, researchers, staff, and institutions to access online resources with reduced account management complexity.
layout: provider
modified: '2026-10-13'
name: eduGAIN
nav: Providers
network: true
overview: eduGAIN is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Identity Federation, SSO, Education, Research, and Identity and Access Management.
random_paper: 13
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 18.4
      score: 4.8
      weight: 0.15
    base: 9.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.74
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 14.3
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edugain/edugain-2026-11-03T131320.png
security:
- kind: domain-security
  name: eduGAIN Domain Security
  slug: edugain-domain-security
  summary_line: TLSv1.3 · DMARC
slug: edugain
tags:
- Identity Federation
- SSO
- Education
- Research
- Identity and Access Management
website: https://edugain.org/
---
