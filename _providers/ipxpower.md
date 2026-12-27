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
  href: https://artifacts.apis.io/ipxpower/hosts/ipxpower-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ipxpower-hosts.yml
- group: other
  href: https://artifacts.apis.io/ipxpower/vendors/ipxpower-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ipxpower-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ipxpower/security/ipxpower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipxpower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipxpower.com
- group: company
  title: ''
  type: About
  url: https://ipxpower.com/about/
- group: other
  title: ''
  type: Portfolio
  url: https://ipxpower.com/portfolio/
- group: company
  title: ''
  type: Careers
  url: https://ipxpower.com/careers/
- group: operate
  title: ''
  type: PressReleases
  url: https://ipxpower.com/press-releases
- group: operate
  title: ''
  type: Contact
  url: https://ipxpower.com/get-in-touch/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ipxpower.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ipx-power
coverage:
  checked: '2026-12-14'
  detail: The provider's website offers no developer documentation or API references.
  evidence:
  - status: 200
    url: https://ipxpower.com
  reason: not-a-software-company
  state: none
created: '2026-12-13'
description: IPX Power is a clean energy company focused on developing, owning, and operating utility‑scale solar and battery storage projects across the United States. The firm provides critical infrastructure for renewable power generation, offering development, construction, and long‑term fleet operations services to support the transition to sustainable energy.
image: https://ipxpower.com/wp-content/uploads/2026/03/IPXPower_Logo.png
layout: provider
modified: '2026-12-13'
name: IPX Power
nav: Providers
network: true
overview: IPX Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clean Energy, Solar, Battery Storage, and Infrastructure.
random_paper: 14
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 13.2
      score: 5.5
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.55
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: IPX Power Domain Security
  slug: ipxpower-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ipxpower
tags:
- Company
- Clean Energy
- Solar
- Battery Storage
- Infrastructure
website: https://ipxpower.com
---
