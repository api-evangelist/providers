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
  url: https://immersed.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://immersed.com/setup
- group: commercial
  title: ''
  type: Pricing
  url: https://immersed.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://immersed.helpscoutdocs.com/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/immersedteam/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://immersed.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://immersed.com/privacy
- group: agent
  href: https://artifacts.apis.io/immersed/llms/immersed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/immersed-llms.txt
- group: auth
  href: https://artifacts.apis.io/immersed/security/immersed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immersed-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/immersed/terms/immersed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/immersed-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/immersed/privacy/immersed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/immersed-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/immersed/eligibility/immersed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/immersed-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/immersed/ai-preferences/immersed-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/immersed-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/immersed/data-license/immersed-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/immersed-data-license.yml
created: '2026-07-17'
description: Immersed is a spatial-computing company that turns AR/VR headsets into portable multi-monitor workspaces for remote work, coding, and collaboration. Its free desktop agent streams up to five virtual screens into headsets such as Meta Quest, Apple Vision Pro, GalaxyXR, and Pico, adding solo focus environments plus multi-user telepresence with screen sharing and whiteboarding. Immersed is also building Visor, its own lightweight 4K-per-eye standalone headset. The company is Techstars-backed. Immersed publishes no public developer API, SDK, or developer portal; this profile captures its public web, product, security, and llms.txt surface for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/immersed.png
layout: provider
modified: '2026-07-19'
name: Immersed
nav: Providers
network: true
overview: 'Immersed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Reality, Augmented Reality, Spatial Computing, and Productivity.


  Immersed''s developer surface includes getting-started guide, pricing, support, engineering blog, and 10 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.52
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/immersed/immersed-2026-07-25T222127.png
security:
- kind: domain-security
  name: Immersed Domain Security
  slug: immersed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: immersed
tags:
- Company
- Virtual Reality
- Augmented Reality
- Spatial Computing
- Productivity
- Remote Work
- Collaboration
- Headsets
website: https://immersed.com/
---
