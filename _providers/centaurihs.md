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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Centauri Health Solutions connecting health plans and providers.
  name: Centauri Health Solutions API
  slug: centauri-health-solutions-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/centaurihs/well-known/centaurihs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/centaurihs-well-known.yml
- group: other
  href: https://artifacts.apis.io/centaurihs/hosts/centaurihs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/centaurihs-hosts.yml
- group: other
  href: https://artifacts.apis.io/centaurihs/vendors/centaurihs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/centaurihs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.centaurihs.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.centaurihs.com/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.centaurihs.com/
- group: auth
  href: https://artifacts.apis.io/centaurihs/security/centaurihs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/centaurihs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://centaurihs.com
coverage:
  checked: '2026-12-13'
  detail: Developer portal at https://portal.centaurihs.com/ returns a JavaScript-rendered page with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://portal.centaurihs.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Centauri Health Solutions (Centaurihs) is a healthcare technology company that connects health plans, providers, and technology partners through a secure network. It offers solutions such as Member Connect, Clinical Connect, Network Connect, and Claros Intelligence to facilitate data exchange, risk adjustment, quality optimization, and care management. The platform supports Medicare Advantage, Medicaid, and commercial health plans, helping members access benefits and providers deliver coordinated care.
image: https://www.centaurihs.com/wp-content/uploads/2026/09/centauri-og.png
layout: provider
modified: '2026-12-13'
name: Centauri Health Solutions
nav: Providers
network: true
overview: Centauri Health Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Technology, Data Exchange, Health Plans, and Provider Network.
random_paper: 38
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 12.1
      score: 13.8
      weight: 0.15
    base: 10.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.23
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Centauri Health Solutions Domain Security
  slug: centaurihs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: centaurihs
tags:
- Healthcare
- Technology
- Data Exchange
- Health Plans
- Provider Network
website: https://centaurihs.com
---
