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
  href: https://artifacts.apis.io/human-archive/security/human-archive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/human-archive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.humanarchive.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.humanarchive.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.humanarchive.ai/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://www.humanarchive.ai/contact.html
- group: commercial
  href: https://artifacts.apis.io/human-archive/terms/human-archive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/human-archive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/human-archive/privacy/human-archive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/human-archive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/human-archive/eligibility/human-archive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/human-archive-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/human-archive/ai-preferences/human-archive-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/human-archive-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/human-archive/data-license/human-archive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/human-archive-data-license.yml
created: '2026-07-17'
description: Human Archive is a Stanford- and Berkeley-founded, Y Combinator-funded data lab building foundational multimodal datasets for training AI and robotics systems to understand human movement and interaction. It collects and labels first-person video, RGB-D, audio, tactile, and motion-capture data from a network of 100,000+ contributors and 500+ industry partners, and provides dataset access to researchers and enterprise partners through a customer dashboard on request. The company is a B2B data infrastructure provider rather than a self-serve platform, and does not publish a public developer API, SDKs, or developer documentation at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/human-archive.png
layout: provider
modified: '2026-07-19'
name: Human Archive
nav: Providers
network: true
overview: 'Human Archive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Artificial Intelligence, Machine Learning, and Datasets.


  Human Archive''s developer surface includes support and 9 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 17.9
      score: 7.9
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.64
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
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/human-archive/human-archive-2026-07-25T221643.png
security:
- kind: domain-security
  name: Human Archive Domain Security
  slug: human-archive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: human-archive
tags:
- Company
- Data
- Artificial Intelligence
- Machine Learning
- Datasets
- Robotics
- Multi-Modal
- Data Labeling
website: https://www.humanarchive.ai/
---
