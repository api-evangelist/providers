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
  href: https://artifacts.apis.io/calyxo/well-known/calyxo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/calyxo-well-known.yml
- group: other
  href: https://artifacts.apis.io/calyxo/hosts/calyxo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calyxo-hosts.yml
- group: other
  href: https://artifacts.apis.io/calyxo/vendors/calyxo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/calyxo-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://calyxoinc.com/about-calyxo-inc-old-2/team/
- group: auth
  href: https://artifacts.apis.io/calyxo/security/calyxo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calyxo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://calyxoinc.com/
- group: company
  title: ''
  type: Blog
  url: https://calyxoinc.com/calyxo-news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calyxoinc.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calyxoinc.com/website-terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/calyxo/terms/calyxo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calyxo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calyxo/privacy/calyxo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calyxo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calyxo/eligibility/calyxo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calyxo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/calyxo/data-license/calyxo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calyxo-data-license.yml
coverage:
  checked: '2026-10-06'
  detail: The portal at https://portal.calyxoinc.com returns HTML with no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://portal.calyxoinc.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Calyxo is a medical device company focused on revolutionizing kidney stone care with the world’s first all‑in‑one kidney stone treatment system. Their CVAC System combines ureteroscopy, laser lithotripsy, micro‑jet irrigation, dynamic aspiration and stone collection, delivering minimally invasive, high‑efficacy stone clearance. Founded in 2016, Calyxo operates as a standalone nephrology hospital and has raised significant Series F funding to advance its innovative technologies.
image: https://calyxoinc.com/wp-content/uploads/2026/02/calyxo-aua-2024-og-image.png
layout: provider
modified: '2026-10-06'
name: Calyxo
nav: Providers
network: true
overview: 'Calyxo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Devices, Kidney Stone Care, Healthcare, Innovation, and Series F.


  Calyxo''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 12.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calyxo/calyxo-2026-11-03T123045.png
security:
- kind: domain-security
  name: Calyxo Domain Security
  slug: calyxo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: calyxo
tags:
- Medical Devices
- Kidney Stone Care
- Healthcare
- Innovation
- Series F
website: https://calyxoinc.com/
---
