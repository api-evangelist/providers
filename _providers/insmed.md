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
  url: https://www.insmed.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.insmed.com/global-privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.insmed.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://insmed.com/contact-us/
- group: auth
  href: https://artifacts.apis.io/insmed/security/insmed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insmed-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/insmed/terms/insmed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/insmed-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/insmed/privacy/insmed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/insmed-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/insmed/eligibility/insmed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/insmed-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/insmed/ai-preferences/insmed-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/insmed-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/insmed/data-license/insmed-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/insmed-data-license.yml
created: '2026-07-17'
description: Insmed Incorporated is a NASDAQ-listed (INSM) global biopharmaceutical company developing and commercializing therapies for people with serious and rare diseases. Its approved medicines include ARIKAYCE (amikacin liposome inhalation suspension) for refractory Mycobacterium avium complex lung disease and BRINSUPRI (brensocatib) for bronchiectasis. The company advances a pipeline across pulmonary, inflammatory, and rare-disease indications and runs early-innovation science platforms in gene therapy with targeted delivery, protein deimmunization, RNA end-joining, and synthetic rescue. Insmed operates patient-facing surfaces such as a clinical-trials portal and an investigator-initiated-research program, but publishes no public developer API, OpenAPI, or developer portal at this time. This profile was surfaced as a Bessemer Venture Partners portfolio lead and enriched with identity and domain-security data only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/insmed.png
layout: provider
modified: '2026-07-19'
name: Insmed
nav: Providers
network: true
overview: 'Insmed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Biopharmaceutical, Pharmaceuticals, and Healthcare.


  Insmed''s developer surface includes support and 9 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insmed/insmed-2026-07-25T222544.png
security:
- kind: domain-security
  name: Insmed Domain Security
  slug: insmed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: insmed
tags:
- Company
- Biotechnology
- Biopharmaceutical
- Pharmaceuticals
- Healthcare
- Rare Disease
- Clinical Trials
- Life Sciences
website: https://www.insmed.com/
---
