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
  href: https://artifacts.apis.io/treex-robotics/security/treex-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/treex-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://treex.ai
- group: operate
  title: ''
  type: Contact
  url: https://treex.ai/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://treex.ai/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://treex.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://treex.ai/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/treex-robotics/llms/treex-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/treex-robotics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/treex-robotics/terms/treex-robotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/treex-robotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/treex-robotics/privacy/treex-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/treex-robotics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/treex-robotics/eligibility/treex-robotics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/treex-robotics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/treex-robotics/ai-preferences/treex-robotics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/treex-robotics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/treex-robotics/data-license/treex-robotics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/treex-robotics-data-license.yml
created: '2026-07-17'
description: TreeX Robotics is an Israeli physical-AI company founded in 2024 that is bringing autonomous robotics to outdoor field operations at scale. TreeX replaces human field crews with fleets of physical AI-powered autonomous workers that perform high-skill field operations as an on-demand labor service, regardless of terrain or ground conditions. The company is backed by Lightspeed Venture Partners (seed, 2024) and operates in Israel, the United States, and Italy. TreeX publishes no public developer portal, API documentation, or SDKs at this time.
image: https://treex.ai/wp-content/uploads/2026/06/cropped-favicon_white-192x192.png
layout: provider
modified: '2026-07-21'
name: TreeX Robotics
nav: Providers
network: true
overview: TreeX Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Physical AI, Autonomous Systems, and Field Operations.
random_paper: 26
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 11.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/treex-robotics/treex-robotics-2026-09-02T164206.png
security:
- kind: domain-security
  name: TreeX Robotics Domain Security
  slug: treex-robotics-domain-security
  summary_line: TLSv1.3
slug: treex-robotics
tags:
- Company
- Robotics
- Physical AI
- Autonomous Systems
- Field Operations
- AgTech
- Artificial Intelligence
- Automation
website: https://treex.ai
---
