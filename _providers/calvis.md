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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 31.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/calvis/security/calvis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calvis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://calvis.com
- group: company
  title: ''
  type: Blog
  url: https://calvis.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.calvis.com/auth/login
- group: start
  title: ''
  type: Login
  url: https://app.calvis.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calvis.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calvis.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://calvis.com/#contact
- group: agent
  href: https://artifacts.apis.io/calvis/llms/calvis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calvis-llms.txt
- group: other
  title: ''
  type: iOS App
  url: https://apps.apple.com/us/app/calvis/id6502692141
- group: other
  title: ''
  type: Android App
  url: https://play.google.com/store/apps/details?id=com.calvis
- group: commercial
  href: https://artifacts.apis.io/calvis/terms/calvis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calvis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calvis/privacy/calvis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calvis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calvis/eligibility/calvis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calvis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/calvis/ai-preferences/calvis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/calvis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/calvis/data-license/calvis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calvis-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://calvis.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Calvis is a multi-agency security guard marketplace that connects businesses with vetted, state-licensed, background-checked security guards from multiple professional agencies across 40+ US cities. Founded in 2023 and headquartered in Miami, Florida, the platform pairs on-demand booking with AI-powered deployment matching, real-time GPS tracking and geofencing, live AI coaching delivered to guards through an earpiece, and automated incident reporting and site analytics. Businesses book unarmed, armed, event, retail, construction, corporate, residential, hospital, cannabis, and school security through the web platform and iOS/Android apps, while security professionals join the network to find work. Calvis is backed by Version One Ventures.
image: https://calvis.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.calvis.com over HTTP.
  name: Calvis MCP Server
  slug: calvis
modified: '2026-07-18'
name: Calvis
nav: Providers
network: true
overview: 'Calvis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Physical Security, Security Guards, and Marketplace.


  Calvis'' developer surface includes engineering blog, signup flow, support, and 14 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 14.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.78
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 10.9
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calvis/calvis-2026-07-25T204247.png
security:
- kind: domain-security
  name: Calvis Domain Security
  slug: calvis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: calvis
tags:
- Company
- Security
- Physical Security
- Security Guards
- Marketplace
- Public Safety
- Workforce
- On-Demand
- Artificial Intelligence
website: https://calvis.com
---
