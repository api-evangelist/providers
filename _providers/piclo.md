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
- description: API for Piclo platform
  name: Piclo API
  slug: piclo-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.piclo.com/security
- group: other
  href: https://artifacts.apis.io/piclo/hosts/piclo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/piclo-hosts.yml
- group: other
  href: https://artifacts.apis.io/piclo/vendors/piclo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/piclo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.piclo.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.piclo.com/form/sign-up
- group: auth
  title: ''
  type: Security
  url: https://www.piclo.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.piclo.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.piclo.com/plans
- group: other
  title: ''
  type: Leadership
  url: https://www.piclo.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.piclo.com/blog
- group: auth
  href: https://artifacts.apis.io/piclo/security/piclo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/piclo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/piclo/security/piclo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/piclo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/piclo/security/piclo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/piclo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://piclo.energy
coverage:
  checked: '2026-12-19'
  detail: Docs site requires JavaScript rendering and no OpenAPI spec was discoverable
  evidence:
  - status: error
    url: https://docs.picloflex.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Piclo operates the world’s leading independent marketplace for energy flexibility, helping make more of the grid we already have across North America, Europe, and Australia. It connects flexibility providers, grid operators and large energy users to unlock new revenue streams and improve grid efficiency.
layout: provider
modified: '2026-12-18'
name: Piclo
nav: Providers
network: true
overview: 'Piclo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Marketplace, Flexibility, and Grid.


  Piclo''s developer surface includes signup flow, pricing, engineering blog, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 13.2
      score: 23.3
      weight: 0.15
    base: 17.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.53
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 17.4
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Piclo Domain Security
  slug: piclo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Piclo Vulnerability Disclosure
  slug: piclo-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Piclo Trust Center
  slug: piclo-trust-center
  summary_line: ISO 27001, GDPR
slug: piclo
tags:
- Company
- Energy
- Marketplace
- Flexibility
- Grid
website: https://piclo.energy
---
