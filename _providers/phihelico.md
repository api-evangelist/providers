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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/phihelico/well-known/phihelico-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phihelico-well-known.yml
- group: other
  href: https://artifacts.apis.io/phihelico/hosts/phihelico-hosts.yml
  title: ''
  type: Hosts
  url: hosts/phihelico-hosts.yml
- group: other
  href: https://artifacts.apis.io/phihelico/vendors/phihelico-vendors.yml
  title: ''
  type: Vendors
  url: vendors/phihelico-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phihelico.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phihelico.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/phihelico/security/phihelico-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phihelico-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phihelico.com
coverage:
  checked: '2026-12-14'
  detail: PHI Aviation LLC offers helicopter transport services and does not expose a public API surface.
  evidence:
  - status: 200
    url: https://phihelico.com
  reason: tenant-only
  state: none
created: '2026-12-14'
description: PHI Aviation LLC provides global helicopter transportation and aviation services, delivering safe and reliable solutions for energy providers, hospitals, air medical organizations, government and military clients. Established in 1949, the company operates a fleet of over 200 helicopters worldwide, offering passenger transport, search and rescue, wind marine pilot transfer, and MRO services. Their commitment to safety, quality, and efficiency is reflected in core values and extensive industry experience, serving customers across North America, Latin America, Africa, Australia, New Zealand, Southeast Asia, and the Eastern Mediterranean.
image: https://phihelico.com/wp-content/uploads/2022/01/down-arrow.jpg
layout: provider
modified: '2026-12-14'
name: PHI Aviation LLC
nav: Providers
network: true
overview: PHI Aviation LLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Aviation, Helicopter, Transportation, Energy Services, and Air Medical.
random_paper: 29
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.02
      facet: regulatory
      mean: 13.2
      score: 13.3
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.24
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PHI Aviation LLC Domain Security
  slug: phihelico-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: phihelico
tags:
- Aviation
- Helicopter
- Transportation
- Energy Services
- Air Medical
website: https://phihelico.com
---
