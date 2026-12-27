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
  href: https://artifacts.apis.io/escient-pharmaceuticals/security/escient-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/escient-pharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.escientpharma.com
- group: company
  title: ''
  type: Blog
  url: https://www.escientpharma.com/news/
- group: operate
  title: ''
  type: Support
  url: https://www.escientpharma.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.escientpharma.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.escientpharma.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/escient-pharmaceuticals/terms/escient-pharmaceuticals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/escient-pharmaceuticals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/escient-pharmaceuticals/privacy/escient-pharmaceuticals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/escient-pharmaceuticals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/escient-pharmaceuticals/eligibility/escient-pharmaceuticals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/escient-pharmaceuticals-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/escient-pharmaceuticals/ai-preferences/escient-pharmaceuticals-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/escient-pharmaceuticals-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/escient-pharmaceuticals/data-license/escient-pharmaceuticals-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/escient-pharmaceuticals-data-license.yml
created: '2026-07-17'
description: Escient Pharmaceuticals is a San Diego, California clinical-stage biopharmaceutical company developing first-in-class, oral small-molecule therapeutics targeting Mas-related G protein-coupled receptors (MRGPRs) along the neurosensory-inflammatory axis. Its lead programs are EP262, an MRGPRX2 antagonist for mast-cell-mediated diseases such as chronic spontaneous and inducible urticaria and atopic dermatitis, and EP547, an MRGPRX4 antagonist for cholestatic and uremic pruritus. The company was backed by New Enterprise Associates (NEA) and was acquired by Incyte Corporation on May 30, 2024. Escient operates a corporate marketing website only and publishes no public API, developer program, or machine-readable API specification; this profile captures its identity and domain-security posture for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/escient-pharmaceuticals.png
layout: provider
modified: '2026-07-19'
name: Escient Pharmaceuticals
nav: Providers
network: true
overview: 'Escient Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Pharmaceuticals, Biotechnology, and Clinical Stage.


  Escient Pharmaceuticals'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.75
      facet: regulatory
      mean: 12.1
      score: 7.1
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.85
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/escient-pharmaceuticals/escient-pharmaceuticals-2026-07-25T213617.png
security:
- kind: domain-security
  name: Escient Pharmaceuticals Domain Security
  slug: escient-pharmaceuticals-domain-security
  summary_line: no transport/DNS hardening detected
slug: escient-pharmaceuticals
tags:
- Company
- Life Sciences
- Pharmaceuticals
- Biotechnology
- Clinical Stage
- Drug Discovery
- Immunology
- Dermatology
website: https://www.escientpharma.com
---
