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
  href: https://artifacts.apis.io/tulavi-therapeutics/hosts/tulavi-therapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tulavi-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/tulavi-therapeutics/vendors/tulavi-therapeutics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tulavi-therapeutics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tulavi.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tulavi.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://tulavi.com/news/
- group: auth
  href: https://artifacts.apis.io/tulavi-therapeutics/security/tulavi-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tulavi-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tulavi.com
coverage:
  detail: Tulavi Therapeutics provides biotech hydrogel products and does not expose a public API.
  evidence:
  - status: 200
    url: https://tulavi.com
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Tulavi Therapeutics develops an innovative Adaptive Hydrogel Technology designed to support nerve healing, aiming to improve outcomes in neuroma prevention, adhesion reduction, and nerve repair. Their fully absorbable hydrogel platform, built on technology safely used in over ten million patients worldwide, offers a 90% water composition that forms instantly in situ without sutures, providing consistent results and conforming perfectly to each nerve.
layout: provider
modified: '2026-12-24'
name: Tulavi Therapeutics
nav: Providers
network: true
overview: Tulavi Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Medical Devices, Hydrogel, and Nerve Repair.
random_paper: 3
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tulavi Therapeutics Domain Security
  slug: tulavi-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tulavi-therapeutics
tags:
- Company
- Biotechnology
- Medical Devices
- Hydrogel
- Nerve Repair
website: https://tulavi.com
---
