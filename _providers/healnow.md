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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/healnow/hosts/healnow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healnow-hosts.yml
- group: other
  href: https://artifacts.apis.io/healnow/vendors/healnow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healnow-vendors.yml
- group: auth
  href: https://artifacts.apis.io/healnow/security/healnow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healnow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.healnow.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.healnow.io/legal/terms-of-service---smb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.healnow.io/legal/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pharmacy.healnow.io/
coverage:
  checked: '2026-12-03'
  detail: Docs at https://pharmacy.runontabz.com render only via JavaScript, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://pharmacy.runontabz.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: HealNow is a pharmacy commerce platform that streamlines payments, messaging, refills, and revenue for independent and enterprise pharmacies. It offers secure online payments, two‑way patient messaging, built‑in OTC upsells, auto‑refill, and compliance with HIPAA, PCI, and TCPA. The platform powers hundreds of thousands of scripts each month, providing APIs for custom flows, integration, and scaling across locations.
image: https://cdn.prod.website-files.com/68642b6337560ab3d47a93aa/6866e9789d80efc4a7ebf863_OpenGraph%20(1).png
layout: provider
modified: '2026-12-03'
name: HealNow
nav: Providers
network: true
overview: HealNow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmacy Payments, Patient Messaging, Pharmacy Commerce, and Checkout Platform.
random_paper: 22
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    base: 9.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.33
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 7.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healnow/healnow-2026-12-08T214032.png
security:
- kind: domain-security
  name: HealNow Domain Security
  slug: healnow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: healnow
tags:
- Pharmacy Payments
- Patient Messaging
- Pharmacy Commerce
- Checkout Platform
website: https://www.healnow.io/
---
