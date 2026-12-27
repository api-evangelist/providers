---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  type: Blog
  url: https://www.wooga.com/press
- group: company
  title: ''
  type: Website
  url: https://www.wooga.com/
- group: operate
  title: ''
  type: Support
  url: https://www.wooga.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wooga.com/legal/en-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wooga.com/legal/en-privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wooga
- group: agent
  href: https://artifacts.apis.io/wooga/llms/wooga-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wooga-llms.txt
- group: build
  href: https://artifacts.apis.io/wooga/packages/wooga-packages.yml
  title: ''
  type: Packages
  url: packages/wooga-packages.yml
- group: agent
  href: https://artifacts.apis.io/wooga/well-known/wooga-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wooga-well-known.yml
- group: auth
  href: https://artifacts.apis.io/wooga/security/wooga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wooga-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/wooga/terms/wooga-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wooga-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wooga/privacy/wooga-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wooga-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wooga/eligibility/wooga-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wooga-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wooga/ai-preferences/wooga-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wooga-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wooga/data-license/wooga-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wooga-data-license.yml
created: '2026-07-17'
description: Wooga is a Berlin-based mobile game developer founded in 2009 and a subsidiary of Playtika, specializing in story-driven casual games such as June's Journey, Ghost Detective and Pearl's Peril. Wooga publishes no public API or developer portal, but maintains an active open-source GitHub organization with its atlas Gradle plugin suite for Unity and mobile build automation, published to the Gradle Plugin Portal and RubyGems. Surfaced in the API Evangelist network as a portfolio company of balderton-capital and hv-capital.
image: https://avatars.githubusercontent.com/u/684356?v=4
layout: provider
modified: '2026-10-06'
name: Wooga
nav: Providers
network: true
overview: 'Wooga is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Mobile Games, Casual Games, and Game Development.


  Wooga''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.28
  coverage:
    artifact_dirs: 14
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wooga/wooga-2026-09-02T170923.png
security:
- kind: domain-security
  name: Wooga Domain Security
  slug: wooga-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wooga
tags:
- Company
- Gaming
- Mobile Games
- Casual Games
- Game Development
- Entertainment
website: https://www.wooga.com/
---
