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
  url: https://www.avomd.com
- group: company
  title: ''
  type: About
  url: https://www.avomd.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.avomd.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avomd.com/data-privacy#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avomd.com/data-privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.avomd.com/resources/avo-achieves-soc-ii-type-2-compliance
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/avomd
- group: auth
  href: https://artifacts.apis.io/avomd/security/avomd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avomd-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/avomd/terms/avomd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avomd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avomd/privacy/avomd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avomd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avomd/compliance/avomd-compliance.yml
  title: ''
  type: Attestations
  url: compliance/avomd-compliance.yml
- group: other
  href: https://artifacts.apis.io/avomd/eligibility/avomd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avomd-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/avomd/data-license/avomd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/avomd-data-license.yml
created: '2026-07-17'
description: AvoMD (Avo) is a clinical AI platform that integrates directly with electronic health record (EHR) systems to power AI copilots for healthcare workflows. It combines EHR data with trusted clinical knowledge bases to support decision-making, documentation, and care delivery across inpatient and outpatient settings. Avo's product line includes Chart Assist, an AI Scribe for ambient clinical documentation, and AI Consult, serving rural and small hospitals, large and mid-size hospitals, and ambulatory care, in partnership with medical societies and knowledge partners. The company is SOC 2 Type II compliant and backed by 500 Global.
image: https://cdn.prod.website-files.com/66253d5f94bb460b0cd728ab/6685e04eadd662916a066c25_avoog.jpg
layout: provider
modified: '2026-07-18'
name: AvoMD
nav: Providers
network: true
overview: 'AvoMD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical Decision Support, Artificial Intelligence, and Electronic Health Records.


  AvoMD''s developer surface includes support and 12 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 12.1
      score: 10.8
      weight: 0.15
    base: 14.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avomd/avomd-2026-07-25T202000.png
security:
- kind: domain-security
  name: AvoMD Domain Security
  slug: avomd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: avomd
tags:
- Company
- Healthcare
- Clinical Decision Support
- Artificial Intelligence
- Electronic Health Records
- Medical
- Clinical Documentation
- Health IT
website: https://www.avomd.com
---
