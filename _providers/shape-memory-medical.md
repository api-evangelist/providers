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
  href: https://artifacts.apis.io/shape-memory-medical/hosts/shape-memory-medical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shape-memory-medical-hosts.yml
- group: other
  href: https://artifacts.apis.io/shape-memory-medical/vendors/shape-memory-medical-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shape-memory-medical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shape-memory-medical/security/shape-memory-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shape-memory-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shapemem.com/
- group: company
  title: ''
  type: About
  url: https://www.shapemem.com/company/
- group: operate
  title: ''
  type: Support
  url: https://www.shapemem.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.shapemem.com/news-events/
- group: company
  title: ''
  type: Careers
  url: https://www.shapemem.com/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shapemem.com/privacy-and-cookie-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shape-memory-medical-inc
created: '2026-12-21'
description: Shape Memory Medical is a San Jose, California medical device company developing embolization devices built on its proprietary shape memory polymer, a porous, radiolucent, bioabsorbable smart polymer that conforms to the anatomy and supports healing. Its products include the IMPEDE, IMPEDE-FX and IMPEDE-FX RapidFill embolization plugs for peripheral vascular use and the TrelliX system for neurovascular use, with clinical trials such as AAA-SHAPE in aortic aneurysm treatment. The company publishes no public developer API.
image: https://www.shapemem.com/wp-content/uploads/2018/03/shapelogodline_218x62.png
layout: provider
modified: '2026-12-24'
name: Shape Memory Medical
nav: Providers
network: true
overview: 'Shape Memory Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Embolization, Shape Memory Polymer, and Vascular.


  Shape Memory Medical''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shape Memory Medical Domain Security
  slug: shape-memory-medical-domain-security
  summary_line: TLSv1.3
slug: shape-memory-medical
tags:
- Company
- Medical Devices
- Embolization
- Shape Memory Polymer
- Vascular
- Neurovascular
- Healthcare
website: https://www.shapemem.com/
---
