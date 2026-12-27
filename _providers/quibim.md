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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/quibim/security/quibim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quibim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quibim.ai/
- group: company
  title: ''
  type: About
  url: https://quibim.ai/about/
- group: operate
  title: ''
  type: Support
  url: https://quibim.ai/support-center-hub/
- group: company
  title: ''
  type: Blog
  url: https://quibim.ai/newsroom/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quibim.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quibim.ai/legal-notice/
- group: auth
  title: ''
  type: TrustCenter
  url: https://quibim.ai/trust-hub/
- group: auth
  title: ''
  type: Compliance
  url: https://quibim.ai/security-measures/
- group: design
  href: https://artifacts.apis.io/quibim/conformance/quibim-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quibim-conformance.yml
- group: auth
  href: https://artifacts.apis.io/quibim/security/quibim-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quibim-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/quibim/terms/quibim-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quibim-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quibim/privacy/quibim-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quibim-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quibim/compliance/quibim-compliance.yml
  title: ''
  type: Attestations
  url: compliance/quibim-compliance.yml
- group: other
  href: https://artifacts.apis.io/quibim/eligibility/quibim-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quibim-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/quibim/data-license/quibim-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quibim-data-license.yml
created: '2026-07-17'
description: QUIBIM is a healthcare AI company that unlocks medical imaging data to improve patient outcomes through quantitative imaging biomarkers and radiomics. Its cloud-based, tissue-agnostic platform ingests, harmonizes, and analyzes imaging data (MRI, CT, PET) to extract automated radiomics and deep-learning imaging biomarkers that support clinical decision-making and biopharma drug development. Regulated clinical products include QP-Prostate, QP-Brain, QP-Liver, QP-Breast, QP-Lung, and the QP-Insights multi-omics platform, several of which are CE and UKCA marked and integrate with hospital PACS systems. QUIBIM is ISO 27001:2022 certified and HIPAA and GDPR compliant. This profile was surfaced as a portfolio company of Partech and enriched by the API Evangelist pipeline; QUIBIM publishes no public developer API surface at this time.
image: https://quibim.ai/wp-content/uploads/quibim-logo.png
layout: provider
modified: '2026-07-20'
name: QUIBIM
nav: Providers
network: true
overview: 'QUIBIM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Imaging, Artificial Intelligence, and Radiology.


  QUIBIM''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 12.1
      score: 14.4
      weight: 0.15
    base: 18.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.83
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quibim/quibim-2026-09-02T152648.png
security:
- kind: domain-security
  name: QUIBIM Domain Security
  slug: quibim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: QUIBIM Trust Center
  slug: quibim-trust-center
  summary_line: ISO 27001, GDPR
slug: quibim
tags:
- Company
- Healthcare
- Medical Imaging
- Artificial Intelligence
- Radiology
- Imaging Biomarkers
- Radiomics
- Life Sciences
- Drug Development
website: https://quibim.ai/
---
