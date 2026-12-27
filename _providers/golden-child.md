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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://mygoldenchild.com/
- group: operate
  title: ''
  type: Support
  url: https://mygoldenchild.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mygoldenchild.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mygoldenchild.com/policies/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/my-golden-child/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/mygoldenchild/
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@mygoldenchild
- group: auth
  href: https://artifacts.apis.io/golden-child/security/golden-child-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/golden-child-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/golden-child/terms/golden-child-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/golden-child-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/golden-child/privacy/golden-child-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/golden-child-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/golden-child/eligibility/golden-child-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/golden-child-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/golden-child/ai-preferences/golden-child-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/golden-child-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/golden-child/data-license/golden-child-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/golden-child-data-license.yml
created: '2026-07-17'
description: Golden Child is a direct-to-consumer pet wellness brand offering fresh, human-grade, vet-formulated dog food delivered on a subscription basis. Founded in 2025 by former Hims & Hers leaders Quentin Lacornerie and Jack Abraham, the company pairs science-backed "main" meals with taste-driven "drizzle" toppers, guided by a two-minute intake quiz that builds a personalized meal plan for each dog. It operates a Shopify Hydrogen storefront at mygoldenchild.com and has raised $37M from Redpoint Ventures, Atomic, and A*. Golden Child publishes no public developer API, documentation, or SDKs; this profile tracks it as a company in the API Evangelist network, surfaced from the Redpoint Ventures portfolio.
image: https://media.mygoldenchild.com/images/og-home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mygoldenchild.com over HTTP.
  name: Golden Child MCP Server
  slug: golden-child
modified: '2026-07-19'
name: Golden Child
nav: Providers
network: true
overview: 'Golden Child is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pets, Dog Food, Pet Nutrition, and Direct to Consumer.


  Golden Child''s developer surface includes support and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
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
    developer_ergonomics: 4.7
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/golden-child/golden-child-2026-07-25T220031.png
security:
- kind: domain-security
  name: Golden Child Domain Security
  slug: golden-child-domain-security
  summary_line: TLSv1.3 · DMARC
slug: golden-child
tags:
- Company
- Pets
- Dog Food
- Pet Nutrition
- Direct to Consumer
- E-Commerce
- Subscription
- Consumer Brand
website: https://mygoldenchild.com/
---
