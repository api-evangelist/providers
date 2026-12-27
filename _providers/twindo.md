---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
api_count: 1
apis:
- description: 'Public machine-readable company profile Twindo publishes for LLMs and agents (linked from the site footer as "LLM JSON API"): products, pricing, output formats, use cases, case studies, and resources '
  name: Twindo LLM JSON API
  slug: twindo-llm-json-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.twindo.com
- group: company
  title: ''
  type: Blog
  url: https://www.twindo.com/category/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.twindo.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.twindo.com/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://www.twindo.com/how-twindo-works/
- group: operate
  title: ''
  type: Support
  url: https://support.twindo.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.twindo.com/occipital-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.twindo.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/occipital
- group: auth
  href: https://artifacts.apis.io/twindo/authentication/twindo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/twindo-authentication.yml
- group: operate
  href: https://artifacts.apis.io/twindo/changelog/twindo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/twindo-changelog.yml
- group: design
  href: https://artifacts.apis.io/twindo/lifecycle/twindo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/twindo-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/twindo/llms/twindo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twindo-llms.txt
- group: agent
  href: https://artifacts.apis.io/twindo/well-known/twindo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/twindo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/twindo/security/twindo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twindo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/twindo/terms/twindo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/twindo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/twindo/privacy/twindo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/twindo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/twindo/eligibility/twindo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/twindo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/twindo/ai-preferences/twindo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/twindo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/twindo/data-license/twindo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/twindo-data-license.yml
created: '2026-07-17'
description: Twindo (formerly Canvas, by Occipital Inc.) is a spatial intelligence platform that turns LiDAR scans captured with an iPhone or iPad into 99%-accurate, editable CAD and BIM as-built models compatible with Revit, AutoCAD, Archicad, Chief Architect, SketchUp, Vectorworks, and 2020 Design. The platform spans Scan to CAD, Plan to CAD, Point Cloud to BIM, a browser Web Viewer, and an enterprise SDK + API for integrating reality capture and structured spatial data into custom workflows. Twindo publishes a machine-readable "LLM JSON API" company profile for LLMs and agents.
image: https://www.twindo.com/wp-content/uploads/2024/09/1208264806111822.kNLjWHflYqS1WJHyqnyq_height640-2.png
layout: provider
modified: '2026-07-21'
name: Twindo
nav: Providers
network: true
overview: 'Twindo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spatial Intelligence, LiDAR, Scan to CAD, and BIM.


  Twindo''s developer surface includes engineering blog, pricing, signup flow, getting-started guide, support, authentication, changelog, and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 24.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.87
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 24.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/twindo/twindo-2026-09-02T164627.png
security:
- kind: authentication
  name: Twindo Authentication
  slug: twindo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Twindo Domain Security
  slug: twindo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: twindo
tags:
- Company
- Spatial Intelligence
- LiDAR
- Scan to CAD
- BIM
- Digital Twin
- Reality Capture
- Architecture
- Construction
- Interior Design
website: https://www.twindo.com
---
