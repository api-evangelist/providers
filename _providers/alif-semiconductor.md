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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/alif-semiconductor/security/alif-semiconductor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alif-semiconductor-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/alif-semiconductor/well-known/alif-semiconductor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alif-semiconductor-well-known.yml
- group: agent
  href: https://artifacts.apis.io/alif-semiconductor/llms/alif-semiconductor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alif-semiconductor-llms.txt
- group: company
  title: ''
  type: Website
  url: https://alifsemi.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alifsemi
- group: docs
  title: ''
  type: Documentation
  url: https://alifsemi.com/support/reference-manuals/view-all/
- group: operate
  title: ''
  type: Support
  url: https://alifsemi.com/support/technical-support/
- group: company
  title: ''
  type: Blog
  url: https://alifsemi.com/blog/
- group: start
  title: ''
  type: Login
  url: https://alifsemi.com/account/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alifsemi.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alifsemi.com/privacypolicy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://alifsemi.com/support/
- group: commercial
  href: https://artifacts.apis.io/alif-semiconductor/terms/alif-semiconductor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alif-semiconductor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alif-semiconductor/privacy/alif-semiconductor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alif-semiconductor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alif-semiconductor/eligibility/alif-semiconductor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alif-semiconductor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alif-semiconductor/ai-preferences/alif-semiconductor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alif-semiconductor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alif-semiconductor/data-license/alif-semiconductor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alif-semiconductor-data-license.yml
created: '2026-07-17'
description: 'Alif Semiconductor is a fabless semiconductor company headquartered in Pleasanton, California with engineering operations in Grenoble, France. It designs secure, AI/ML-enabled 32-bit microcontrollers and fusion processors for edge computing, built around Arm Cortex-M55 cores and dedicated Arm Ethos-U55 Neural Processing Units. Its Ensemble (E1C, E1, E3, E4, E5, E6, E7, E8) and Balletto (B1) product families target battery-powered edge AI and generative-AI workloads, pairing hardware AI acceleration with autonomous aiPM power management and a multilayered hardware Root of Trust security subsystem. Alif ships an embedded developer surface rather than a public web API: a Zephyr-based SDK, CMSIS Device Family Packs, VS Code project templates, the Conductor configuration tool, evaluation kits, datasheets, and reference manuals published across its support hub and GitHub organization. Added to the API Evangelist network as a portfolio company of Lightspeed Venture Partners and Mayfield.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alif-semiconductor.png
layout: provider
modified: '2026-07-17'
name: Alif Semiconductor
nav: Providers
network: true
overview: 'Alif Semiconductor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Microcontrollers, Edge AI, and Machine Learning.


  Alif Semiconductor''s developer surface includes documentation, support, engineering blog, and 14 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 19.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.89
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alif-semiconductor/alif-semiconductor-2026-07-25T195619.png
security:
- kind: domain-security
  name: Alif Semiconductor Domain Security
  slug: alif-semiconductor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alif-semiconductor
tags:
- Company
- Semiconductors
- Microcontrollers
- Edge AI
- Machine Learning
- Embedded Systems
- IoT
- Hardware
- Arm Cortex-M55
- Neural Processing Unit
website: https://alifsemi.com
---
