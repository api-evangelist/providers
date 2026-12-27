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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://nference.com
- group: company
  title: ''
  type: Blog
  url: https://nference.com/blog
- group: company
  title: ''
  type: About
  url: https://nference.com/about-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nference.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nference.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/nference/security/nference-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nference-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://nference.com/trust
- group: auth
  href: https://artifacts.apis.io/nference/security/nference-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nference-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://nference.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/nference/security/nference-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nference-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nference/terms/nference-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nference-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nference/privacy/nference-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nference-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nference/compliance/nference-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nference-compliance.yml
- group: other
  href: https://artifacts.apis.io/nference/eligibility/nference-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nference-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nference/ai-preferences/nference-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nference-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nference/data-license/nference-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nference-data-license.yml
created: '2026-07-17'
description: nference is a healthcare-AI company that builds an agentic intelligence layer for clinical research and drug development. Its nSights platform aggregates and analyzes de-identified multimodal patient data at massive scale — 1.4 billion+ clinical notes, 10 billion+ radiology images, 20 million+ digitized pathology whole-slide images, 12 million+ ECG waveforms, and 100 million+ echocardiogram videos — extracting 30,000+ clinical biomarkers to help life-sciences and health-system partners design patient cohorts, explore patient journeys, annotate data for model development, and run advanced data-science workflows across cardiology, oncology, immunology, rare diseases, neurology, infectious diseases, and nephrology. nference spun out the venture companies Anumana (ECG-based biomarker discovery) and Pramana (digital pathology). The company operates as an enterprise B2B platform with no public self-serve API; it is profiled here for its security, compliance, and governance posture.
  Backed by Matrix Partners.
image: https://nference.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: nference
nav: Providers
network: true
overview: 'nference is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Artificial Intelligence, Clinical Research, and Life Sciences.


  nference''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.34
      facet: regulatory
      mean: 12.1
      score: 21.0
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.63
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nference/nference-2026-08-07T185227.png
security:
- kind: domain-security
  name: nference Domain Security
  slug: nference-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: nference Vulnerability Disclosure
  slug: nference-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: nference Trust Center
  slug: nference-trust-center
  summary_line: ISO/IEC 27001:2022, HIPAA
slug: nference
tags:
- Company
- Health Tech
- Artificial Intelligence
- Clinical Research
- Life Sciences
- Medical Imaging
- Data Science
- Biomarkers
website: https://nference.com
---
