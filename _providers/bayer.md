---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 12
common:
- group: auth
  href: https://artifacts.apis.io/bayer/security/bayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bayer-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bayer-Group
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bayer
- group: company
  title: ''
  type: Website
  url: https://www.bayer.com/
- group: other
  title: ''
  type: Pharmaceuticals
  url: https://www.bayer.com/en/pharma/pharmaceuticals
- group: other
  title: ''
  type: ConsumerHealth
  url: https://www.bayer.com/en/consumer-health/consumer-health
- group: other
  title: ''
  type: CropScience
  url: https://www.cropscience.bayer.com/
- group: build
  title: ''
  type: ClimateFieldView
  url: https://climate.com/
- group: start
  title: ''
  type: ClinicalTrials
  url: https://www.clinicaltrials.bayer.com/
- group: other
  title: ''
  type: DataSharing
  url: https://vivli.org/members/bayer/
- group: other
  title: ''
  type: Suppliers
  url: https://www.bayer.com/en/suppliers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bayer.com/en/data-protection
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bayer.com/en/terms-and-conditions
- group: operate
  title: ''
  type: Contact
  url: https://www.bayer.com/en/contact
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bayer-group/ascent-epi-demo
created: '2026-05-05'
description: Bayer is a German multinational pharmaceutical and life sciences company operating across pharmaceuticals, consumer health, and crop science. Bayer does not publish a single corporate-level public developer portal; integration is delivered through enterprise partner programs, the Bayer Crop Science Climate FieldView ecosystem (partner-gated APIs and certified-partner integrations), pharmacovigilance and clinical-trial data exchange, and EDI / x12 channels with distributors and pharmacy benefit managers.
features:
- description: Bayer Crop Science's Climate FieldView platform supports certified third-party integrations for field data sharing, planting prescriptions, and equipment-monitor data via a partner program.
  name: Climate FieldView Partner Ecosystem
- description: Bayer publishes registered clinical trial information and posts results to public registries including clinicaltrials.gov and the EU CTR.
  name: Clinical Trial Information
- description: Anonymized patient-level clinical trial data is made available to qualified researchers via the Vivli platform.
  name: Patient-Level Data Sharing
- description: Healthcare professionals can request product and safety information through country-specific medical information sites.
  name: Medical Information Portal
- description: Drug ordering, returns, chargebacks, and shipment notifications are exchanged with distributors via standardized x12 EDI transactions.
  name: Distributor and Wholesaler EDI
- description: Adverse-event reports are received via regulatory channels (E2B, FAERS, EudraVigilance) rather than a public API.
  name: Pharmacovigilance Submissions
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bayer.png
layout: provider
modified: '2026-05-16'
name: Bayer
nav: Providers
network: true
overview: Bayer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmaceuticals, Agriculture, Healthcare, Chemicals, and Crop Science.
random_paper: 11
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 11.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.16
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bayer/bayer-2026-06-20T173052.png
security:
- kind: domain-security
  name: Bayer Domain Security
  slug: bayer-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bayer
tags:
- Pharmaceuticals
- Agriculture
- Healthcare
- Chemicals
- Crop Science
use_cases:
- description: Equipment OEMs, agronomy services, and ag-data platforms integrate with Climate FieldView to share planting, application, and harvest data.
  name: Precision Agriculture Integration
- description: Researchers find and link Bayer-sponsored studies into clinical evidence and real-world data platforms.
  name: Clinical Research Data Discovery
- description: Distributors integrate order, shipment, and chargeback flows with Bayer's commercial supply chain via EDI.
  name: Pharma Supply Chain Integration
- description: HCPs and medical-information vendors retrieve dosing, contraindication, and interaction information for clinical decision support.
  name: Medical Affairs Engagement
- description: Authorities, retailers, and growers consume Bayer-published stewardship guidance for safe and sustainable product use.
  name: Crop Protection Stewardship
website: https://www.bayer.com/
---
