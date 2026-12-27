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
- group: auth
  href: https://artifacts.apis.io/voom-medical-devices/security/voom-medical-devices-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voom-medical-devices-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.voommedicaldevices.com/
- group: company
  title: ''
  type: About
  url: https://www.voommedicaldevices.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.voommedicaldevices.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voommedicaldevices.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voommedicaldevices.com/terms-of-use
- group: auth
  title: ''
  type: Compliance
  url: https://www.voommedicaldevices.com/compliance
- group: company
  title: ''
  type: Newsroom
  url: https://www.voommedicaldevices.com/about-us/news-events
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/voomdevices
- group: design
  href: https://artifacts.apis.io/voom-medical-devices/conformance/voom-medical-devices-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voom-medical-devices-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voom-medical-devices/llms/voom-medical-devices-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voom-medical-devices-llms.txt
- group: commercial
  href: https://artifacts.apis.io/voom-medical-devices/terms/voom-medical-devices-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voom-medical-devices-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voom-medical-devices/privacy/voom-medical-devices-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voom-medical-devices-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voom-medical-devices/compliance/voom-medical-devices-compliance.yml
  title: ''
  type: Attestations
  url: compliance/voom-medical-devices-compliance.yml
- group: other
  href: https://artifacts.apis.io/voom-medical-devices/eligibility/voom-medical-devices-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voom-medical-devices-eligibility.yml
coverage:
  checked: '2026-09-04'
  detail: Voom manufactures bunion-surgery implants and instrument kits; its entire public site is 22 URLs of product, training and compliance pages, with no api./developer./docs. subdomain resolving and every /.well-known/, /openapi.json and /llms.txt path returning 404.
  evidence:
  - status: 404
    url: https://www.voommedicaldevices.com/openapi.json
  - status: 404
    url: https://www.voommedicaldevices.com/.well-known/agent-card.json
  - status: 404
    url: https://www.voommedicaldevices.com/llms.txt
  - status: 200
    url: https://www.voommedicaldevices.com/sitemap-0.xml
  reason: not-a-software-company
  state: none
created: '2026-09-04'
description: 'Voom Medical Devices, Inc. is an orthopedic medical device and surgical innovation company founded by bunion surgeon Dr. Neal Blitz and headquartered in Brentwood, Tennessee. Voom designs implants and procedural systems for minimally invasive bunion surgery (MIBS) and foot-and-ankle reconstruction, including the patented Revcon non-compression dual-zone bone screw system, the Bunionplasty 360 Bunion Repair procedure, and the MIBS CoPilot Shift + Targeting Guide single-use sterile kit. The company sells to surgeons and hospitals, runs a surgeon training program, and operates the patient-facing Bunionplasty.com procedure site with a doctor locator. It is a physical device manufacturer: it publishes no developer portal, no API documentation and no machine-readable API contract on any host it controls.'
image: https://cdn.sanity.io/images/wu4qotw8/production/d23f8167eb501cf7de5bc1394a7ac4993baf8501-1200x627.jpg
layout: provider
modified: '2026-09-04'
name: Voom Medical Devices
nav: Providers
network: true
overview: 'Voom Medical Devices is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Orthopedics, and Surgery.


  Voom Medical Devices'' developer surface includes support and 14 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 15.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.25
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voom-medical-devices/voom-medical-devices-2026-10-11T133143.png
security:
- kind: domain-security
  name: Voom Medical Devices Domain Security
  slug: voom-medical-devices-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: voom-medical-devices
tags:
- Company
- Medical Devices
- Healthcare
- Orthopedics
- Surgery
- Medical Technology
- Manufacturing
website: https://www.voommedicaldevices.com/
---
