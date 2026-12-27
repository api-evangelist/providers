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
- description: Nanocore provides a high‑strength carbon nanotube composites platform, but no public machine‑readable API contract is published.
  name: Nanocore API
  slug: nanocore-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/nanocore/conformance/nanocore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nanocore-conformance.yml
- group: other
  href: https://artifacts.apis.io/nanocore/hosts/nanocore-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nanocore-hosts.yml
- group: other
  href: https://artifacts.apis.io/nanocore/vendors/nanocore-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nanocore-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nanocore/security/nanocore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanocore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nanocore.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.nanocore.com/what-we-do
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nanocore.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nanocore.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.nanocore.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/nanocore-materials/
coverage:
  checked: '2026-12-16'
  detail: Docs are served via Webflow with JavaScript rendering, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.nanocore.com/what-we-do
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Nanocore develops high‑strength carbon nanotube (CNT) composites using its proprietary LASSO technology. Founded in 2011, the Danish company creates lightweight, strong, and recyclable materials for industries such as aerospace, automotive, construction, and 3D printing. Their mission is to pioneer a green revolution by delivering extraordinarily strong, low‑weight CNT‑based solutions that improve performance while reducing environmental impact.
layout: provider
modified: '2026-12-16'
name: Nanocore
nav: Providers
network: true
overview: 'Nanocore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Materials, Carbon Nanotubes, Industrial Machinery, Energy, and Construction.


  Nanocore''s developer surface includes documentation and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 13.2
      score: 13.7
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nanocore Domain Security
  slug: nanocore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nanocore
tags:
- Materials
- Carbon Nanotubes
- Industrial Machinery
- Energy
- Construction
- Transportation
- Sports Equipment
- Textiles
website: https://www.nanocore.com
---
