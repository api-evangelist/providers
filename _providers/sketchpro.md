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
  href: https://artifacts.apis.io/sketchpro/security/sketchpro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sketchpro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sketchpro.ai/
- group: start
  title: ''
  type: SignUp
  url: https://sketchpro.ai/request-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sketchpro.ai/copilot/terms
- group: operate
  title: ''
  type: Support
  url: https://sketchpro.ai/faq
- group: company
  title: ''
  type: Blog
  url: https://sketchpro.ai/news
- group: commercial
  href: https://artifacts.apis.io/sketchpro/terms/sketchpro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sketchpro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sketchpro/eligibility/sketchpro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sketchpro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sketchpro/ai-preferences/sketchpro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sketchpro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sketchpro/data-license/sketchpro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sketchpro-data-license.yml
created: '2026-07-17'
description: SketchPro is an AI copilot for Autodesk Revit that helps architects and engineers automate construction documentation directly inside their live project models. Delivered as a native Revit plugin (not a public developer API), it executes natural-language instructions to handle dimensioning, tagging, view creation, sheet setup, and scheduling, while adapting to each firm's standards, naming conventions, and documentation logic through an admin-configured AI Knowledge Base. Founded in 2023 and used by architecture practices including SOM, 10 Design, and Little, SketchPro is backed by Khosla Ventures. As of this enrichment pass the company exposes no public API, developer portal, OpenAPI specification, SDKs, or event/webhook surface; API access is described as "contact vendor / not publicly documented."
image: https://sketchpro.ai/images/opengraph_sp_logo.png
layout: provider
modified: '2026-07-21'
name: Sketchpro
nav: Providers
network: true
overview: 'Sketchpro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Architecture, Construction, and AEC.


  Sketchpro''s developer surface includes signup flow, support, engineering blog, and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 15.1
      score: 7.6
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sketchpro/sketchpro-2026-09-02T155721.png
security:
- kind: domain-security
  name: Sketchpro Domain Security
  slug: sketchpro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sketchpro
tags:
- Company
- Artificial Intelligence
- Architecture
- Construction
- AEC
- Revit
- BIM
- Documentation
- Copilot
- Productivity
website: https://sketchpro.ai/
---
