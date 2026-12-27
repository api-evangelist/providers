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
  href: https://artifacts.apis.io/surftheweb/hosts/surftheweb-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/surftheweb-hosts.yml
- group: other
  href: https://artifacts.apis.io/surftheweb/vendors/surftheweb-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/surftheweb-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SurfTheWeb
- group: auth
  href: https://artifacts.apis.io/surftheweb/security/surftheweb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surftheweb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://surftheweb.com
coverage:
  checked: '2026-12-22'
  detail: The provider's website offers no developer documentation or API specifications.
  evidence:
  - status: 200
    url: https://surftheweb.com
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: SurfTheWeb is an ecosystem focused on AI, blockchain, and digital innovation. It offers AI tools, a marketplace, community forums, and the STWcoin utility token that powers its platform. The company seeks partners and investors to advance AI and crypto technologies, providing integration services, event calendars, and a unified login across its services.
image: https://assets.api.gamma.app/0ivl6fwu037oul0/screenshots/i6kk1xh0fjcsxa0/onhqgjje734sppz/slide/IfVfazKOJvIyauIvSiqjCOmaToo
layout: provider
modified: '2026-12-22'
name: Surftheweb
nav: Providers
network: true
overview: Surftheweb is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Blockchain, Marketplace, and Community.
random_paper: 7
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Surftheweb Domain Security
  slug: surftheweb-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: surftheweb
tags:
- Company
- Artificial Intelligence
- Blockchain
- Marketplace
- Community
website: https://surftheweb.com
---
