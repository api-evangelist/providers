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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.haberwater.com
- group: company
  title: ''
  type: Blog
  url: https://www.haberwater.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.haberwater.com/privacy-policies
- group: auth
  title: ''
  type: Compliance
  url: https://www.haberwater.com/security
- group: auth
  href: https://artifacts.apis.io/haber/security/haber-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/haber-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/haber/security/haber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haber-domain-security.yml
- group: other
  href: https://artifacts.apis.io/haber/privacy/haber-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/haber-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/haber/compliance/haber-compliance.yml
  title: ''
  type: Attestations
  url: compliance/haber-compliance.yml
created: '2026-07-17'
description: Haber (Elixa Technologies Private Limited), headquartered in Pune, India with a US presence in Chicago, is an industrial AI company delivering AI-led automation for smart manufacturing across heavy industries including pulp, paper, packaging and tissue, metals and mining, food and beverages, oil and gas, and water/utility institutions. Its product suite spans eLIXA, an IIoT-powered process intelligence platform; Mt. Fuji for historical data storage, visualizations, digital twins and predictive interventions; Kaiznn, an optimization engine for trim-loss reduction, inventory and production scheduling; plus Kensei and FiMorph. The platform emphasizes real-time monitoring, predictive analytics, and enterprise-grade security (SOC 2 Type 2, ISO/IEC 27001:2022). Surfaced as a portfolio company of Accel and enriched into the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/haber.png
layout: provider
modified: '2026-07-19'
name: Haber
nav: Providers
network: true
overview: 'Haber is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, Artificial Intelligence, Industrial Automation, and Smart Manufacturing.


  Haber''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 15.1
      score: 8.2
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.93
  coverage:
    artifact_dirs: 6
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/haber/haber-2026-07-25T220508.png
security:
- kind: domain-security
  name: Haber Domain Security
  slug: haber-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Haber Trust Center
  slug: haber-trust-center
  summary_line: SOC 2, ISO 27001
slug: haber
tags:
- Company
- Automation
- Artificial Intelligence
- Industrial Automation
- Smart Manufacturing
- Industrial IoT
- Process Optimization
- Predictive Analytics
website: https://www.haberwater.com
---
