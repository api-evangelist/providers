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
- description: Fero Labs provides an AI‑driven sustainability platform for heavy‑industry manufacturers.
  name: Fero Labs API
  slug: fero-labs-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ferolabs/hosts/ferolabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ferolabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/ferolabs/vendors/ferolabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ferolabs-vendors.yml
- group: build
  href: https://artifacts.apis.io/ferolabs/packages/ferolabs-packages.yml
  title: ''
  type: SDKs
  url: packages/ferolabs-packages.yml
- group: build
  href: https://artifacts.apis.io/ferolabs/packages/ferolabs-packages.yml
  title: ''
  type: Packages
  url: packages/ferolabs-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ferolabs.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ferolabs.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.ferolabs.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ferolabs.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FeroLabs
- group: auth
  href: https://artifacts.apis.io/ferolabs/security/ferolabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ferolabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ferolabs.com
coverage:
  checked: '2026-12-01'
  detail: Docs redirect to a login page requiring credentials, preventing machine‑readable access.
  evidence:
  - status: 302
    url: https://docs.ferolabs.com/
  reason: partner-login
  state: gated
created: '2026-12-01'
description: Fero Labs provides industrial process optimization software that helps manufacturers improve quality, reduce costs, and minimize emissions. Their platform offers AI‑driven diagnostics, simulation, and production tools across steel, chemicals, oil & gas, cement, and consumer goods industries, supporting sustainable operations and data‑driven decision making.
image: https://craft-ferolabs.transforms.svdcdn.com/production/industries.jpg?w=1200&h=630&q=82&auto=format&fit=crop&dm=1707432359&s=e11e721883c9c6f859df96ca39784ded
layout: provider
modified: '2026-12-01'
name: Fero Labs
nav: Providers
network: true
overview: 'Fero Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Industrial, Sustainability, and Manufacturing.


  Fero Labs'' developer surface includes documentation and 10 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.55
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fero Labs Domain Security
  slug: ferolabs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ferolabs
tags:
- Company
- Artificial Intelligence
- Industrial
- Sustainability
- Manufacturing
- Analytics
website: https://www.ferolabs.com
---
