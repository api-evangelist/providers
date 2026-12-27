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
  href: https://artifacts.apis.io/aletiq/security/aletiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aletiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aletiq.com
- group: company
  title: ''
  type: Blog
  url: https://www.aletiq.com/ressources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.aletiq.com/ressources/contact
- group: start
  title: ''
  type: Login
  url: https://app.aletiq.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aletiq.com/politique-de-confidentialite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aletiq.com/mentions-legales
- group: other
  href: https://artifacts.apis.io/aletiq/privacy/aletiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aletiq-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/aletiq/data-license/aletiq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aletiq-data-license.yml
created: '2026-07-17'
description: Aletiq is a French software company building a next-generation, AI-powered Product Lifecycle Management (PLM) and Product Data Management (PDM) platform for regulated manufacturers. The platform centralizes technical data (CAD files, drawings, bills of materials, configurations, and work instructions), enforces traceability and regulatory compliance, and automates business processes such as approvals, engineering change management, and project milestones. Aletiq emphasizes rapid deployment and high adoption across operational teams, and integrates with major CAD tools (SolidWorks, CATIA, Autodesk Inventor, Siemens NX, Creo) and ERP systems (SAP, Sage, Cegid, Infor, Odoo) via connectors and a custom-integration API. It serves aerospace and defense, medical devices, energy, electronics, automotive, and luxury-goods industries. Aletiq is backed by Point Nine and added to the API Evangelist network as a portfolio-lead profile.
image: https://cdn.prod.website-files.com/6271589098ab6ca52370dccd/63c28643f449c654db9b81ba_Couverture-Aletiq-Solution-PLM-PDM.png
layout: provider
modified: '2026-07-17'
name: Aletiq
nav: Providers
network: true
overview: 'Aletiq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PLM, PDM, Manufacturing, and CAD.


  Aletiq''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.23
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aletiq/aletiq-2026-07-25T195600.png
security:
- kind: domain-security
  name: Aletiq Domain Security
  slug: aletiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aletiq
tags:
- Company
- PLM
- PDM
- Manufacturing
- CAD
- Engineering
- Compliance
- Aerospace
- Medical Devices
website: https://www.aletiq.com
---
