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
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ebrsystemsinc.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.ebrsystemsinc.com/blog
- group: other
  href: https://artifacts.apis.io/ebr-systems/hosts/ebr-systems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ebr-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/ebr-systems/vendors/ebr-systems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ebr-systems-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ebr-systems/security/ebr-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ebr-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ebrsystemsinc.com
coverage:
  checked: '2026-12-21'
  detail: No public API documentation or machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.ebrsystemsinc.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: EBR Systems Inc. develops the WiSE System, the world’s only leadless left ventricular endocardial pacing (LVEP) device for cardiac resynchronization therapy (CRT). The company focuses on innovative medical devices that empower physicians and improve heart failure outcomes, offering clinical evidence, regulatory approvals, and resources for patients and clinicians.
image: https://cdn.prod.website-files.com/65d294370422e51ac69eacc1/65ea56993bd2e8397def4a4a_EBR-Open-Graph.jpg
layout: provider
modified: '2026-12-01'
name: EBR Systems
nav: Providers
network: true
overview: 'EBR Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cardiac Rhythm Management, Medical Devices, Heart Failure, and Leadless Pacing.


  EBR Systems'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 6.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.13
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.2
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EBR Systems Domain Security
  slug: ebr-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ebr-systems
tags:
- Cardiac Rhythm Management
- Medical Devices
- Heart Failure
- Leadless Pacing
website: https://www.ebrsystemsinc.com
---
