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
api_count: 1
apis:
- description: API for the Willem ECG analysis platform (CE-marked Class IIa medical device). Supports bi-directional data exchange for ECG ingestion and cardiac-pattern analysis in EDF, HL7, DICOM, JSON, XML, and P
  name: Willem API
  slug: willem-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.idoven.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://willem-api.idoven.ai/doc
- group: start
  title: ''
  type: GettingStarted
  url: https://user-guides.idoven.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.idoven.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.idoven.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.idoven.ai/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.idoven.ai/
- group: design
  href: https://artifacts.apis.io/idoven/conformance/idoven-conformance.yml
  title: ''
  type: Conformance
  url: conformance/idoven-conformance.yml
- group: auth
  href: https://artifacts.apis.io/idoven/security/idoven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idoven-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/idoven/llms/idoven-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/idoven-llms.txt
- group: commercial
  href: https://artifacts.apis.io/idoven/terms/idoven-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/idoven-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/idoven/privacy/idoven-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/idoven-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/idoven/compliance/idoven-compliance.yml
  title: ''
  type: Attestations
  url: compliance/idoven-compliance.yml
- group: other
  href: https://artifacts.apis.io/idoven/eligibility/idoven-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/idoven-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/idoven/data-license/idoven-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/idoven-data-license.yml
created: '2026-07-17'
description: 'Idoven builds artificial-intelligence solutions for cardiovascular care. Its flagship platform, Willem, is a CE-marked Class IIa medical device that analyzes electrocardiograms (ECGs) to detect, diagnose, and monitor cardiac disease, identifying 22 cardiac patterns and 4 intervals across ambulatory devices, diagnostic ECGs, and insertable cardiac monitors. Idoven serves MedTech companies, Life Sciences (cardiotoxicity monitoring and disease-risk scoring for pharma trials), and preventative remote-screening programs. The Willem API supports bi-directional data exchange in EDF, HL7, DICOM, JSON, XML, and PDF. The company is headquartered in Spain, holds an extensive ISO and IEC certification program, and is backed by Insight Partners and Northzone. Sector: healthcare / cardiology AI.'
image: https://cdn.prod.website-files.com/622f0a4c34214e005c775581/62cef034f22d87ff1ab2c414_62b09a2e715c2055b3a3f04e_open-graph.jpeg
layout: provider
modified: '2026-07-19'
name: IDOVEN
nav: Providers
network: true
overview: 'IDOVEN is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Cardiology, Artificial Intelligence, and Medical Devices.


  IDOVEN''s developer surface includes documentation, getting-started guide, engineering blog, and 12 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 12.1
      score: 20.0
      weight: 0.15
    base: 21.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.49
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 22.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/idoven/idoven-2026-07-25T222035.png
security:
- kind: domain-security
  name: IDOVEN Domain Security
  slug: idoven-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: idoven
tags:
- Company
- Healthcare
- Cardiology
- Artificial Intelligence
- Medical Devices
- ECG
- Diagnostics
- Life Sciences
website: https://www.idoven.ai/
---
