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
- group: company
  title: ''
  type: Website
  url: https://cerpro.io/en/
- group: start
  title: ''
  type: Login
  url: https://platform.cerpro.io/
- group: company
  title: ''
  type: Blog
  url: https://cerpro.io/en/wiki/
- group: auth
  title: ''
  type: Compliance
  url: https://cerpro.io/en/data-security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cerpro.io/en/agb/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cerpro.io/en/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/cerpro/security/cerpro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cerpro-domain-security.yml
- group: other
  href: https://artifacts.apis.io/cerpro/privacy/cerpro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cerpro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cerpro/compliance/cerpro-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cerpro-compliance.yml
created: '2026-07-17'
description: CERPRO is a Berlin-based industrial software company building AI-powered quality-assurance and process automation for small and medium-sized manufacturers. Its flagship product, QualiSpec, uses computer-vision and large-model AI to automatically extract features, dimensions, tolerances and drill-hole specifications from technical drawings (PDF, JPG, DXF) and generate inspection reports and quality documents in customized templates such as VDA, EMPB and inspection plans. This removes manual copy-paste and data-entry work from quality control, cutting documentation time by up to 70-90% and reducing errors while creating a unified data foundation that connects OEMs and suppliers. Since launching in December 2024 the software has been adopted by more than 100 SMEs across aerospace, medical devices and mechanical engineering. CERPRO is a Techstars portfolio company and raised a ~EUR 2M pre-seed round in 2025. The product is delivered as a cloud SaaS platform (platform.cerpro.io)
  hosted on AWS in Germany, with an ISO 27001 certified, GDPR/BDSG-compliant data-security posture.
image: https://cerpro.io/wp-content/uploads/2023/11/CERPRO_Logo-hell.png
layout: provider
modified: '2026-07-18'
name: CERPRO
nav: Providers
network: true
overview: 'CERPRO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Quality Assurance, Artificial Intelligence, and Manufacturing Intelligence.


  CERPRO''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.53
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cerpro/cerpro-2026-07-25T204957.png
security:
- kind: domain-security
  name: CERPRO Domain Security
  slug: cerpro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cerpro
tags:
- Company
- Manufacturing
- Quality Assurance
- Artificial Intelligence
- Manufacturing Intelligence
- Document Extraction
- Software-as-a-Service
- Germany
- Metalworking
- Inspection
website: https://cerpro.io/en/
---
