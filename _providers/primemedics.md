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
- group: design
  href: https://artifacts.apis.io/primemedics/conformance/primemedics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/primemedics-conformance.yml
- group: other
  href: https://artifacts.apis.io/primemedics/hosts/primemedics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/primemedics-hosts.yml
- group: other
  href: https://artifacts.apis.io/primemedics/vendors/primemedics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/primemedics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/primemedics/security/primemedics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/primemedics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://primemedics.com
- group: company
  title: ''
  type: About
  url: https://primemedics.com/about/
- group: company
  title: ''
  type: Blog
  url: https://primemedics.com/blog/
- group: operate
  title: ''
  type: Contact
  url: https://primemedics.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://primemedics.com/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://primemedics.com/legal/terms/
coverage:
  checked: '2026-12-20'
  detail: OpenAPI endpoints on app.primemedics.com and portal hosts returned HTML pages instead of machine‑readable specs.
  evidence:
  - status: 200
    url: https://app.primemedics.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Prime Medics provides on-demand NHS healthcare services, offering clinical capacity and back‑office support to GP practices, PCN networks, and locum providers. Their platform connects trusted, GMC‑registered clinicians with practices needing reliable cover, aiming to reduce workload and improve patient care across the NHS ecosystem.
image: https://marketing-staging.primemedics.com/og-image.png
layout: provider
modified: '2026-12-19'
name: Prime Medics
nav: Providers
network: true
overview: 'Prime Medics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, NHS, On-Demand, Clinical, and GP Practices.


  Prime Medics'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prime Medics Domain Security
  slug: primemedics-domain-security
  summary_line: TLSv1.3
slug: primemedics
tags:
- Healthcare
- NHS
- On-Demand
- Clinical
- GP Practices
website: https://primemedics.com
---
