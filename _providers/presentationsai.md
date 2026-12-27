---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/presentationsai/plans/presentationsai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/presentationsai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.presentations.ai/
- group: start
  title: ''
  type: SignUp
  url: https://app.presentations.ai/
- group: start
  title: ''
  type: Login
  url: https://app.presentations.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.presentations.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.presentations.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.presentations.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.presentations.ai/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@presentations.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/presentations-ai
- group: auth
  href: https://artifacts.apis.io/presentationsai/security/presentationsai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/presentationsai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/presentationsai/terms/presentationsai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/presentationsai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/presentationsai/privacy/presentationsai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/presentationsai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/presentationsai/eligibility/presentationsai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/presentationsai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/presentationsai/ai-preferences/presentationsai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/presentationsai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/presentationsai/data-license/presentationsai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/presentationsai-data-license.yml
created: '2026-07-17'
description: Presentations.ai is an AI-powered presentation platform that turns ideas, documents, and data into professional, on-brand slide decks in minutes and exports fully editable PowerPoint files. The product markets programmatic deck generation via a REST API and webhooks, no-code Zapier and Make connectors, white-label embedding, and data-source connections to Salesforce, HubSpot, Google Sheets, Snowflake, and 50+ others, though it publishes no public developer documentation or API reference. Backed by Accel, the company operates under Singapore terms of service.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/presentationsai.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.presentations.ai over HTTP; 5 tools listed.
  name: Presentations.ai MCP Server
  slug: presentationsai
modified: '2026-07-20'
name: Presentations.ai
nav: Providers
network: true
overview: 'Presentations.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Presentations, Generative AI, and Productivity.


  Presentations.ai''s developer surface includes signup flow, pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: Presentations.ai Plans Pricing
  plan_count: 3
  slug: presentationsai-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 21.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.87
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 19.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/presentationsai/presentationsai-2026-09-02T151941.png
security:
- kind: domain-security
  name: Presentations.ai Domain Security
  slug: presentationsai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: presentationsai
tags:
- Company
- Artificial Intelligence
- Presentations
- Generative AI
- Productivity
- Software-as-a-Service
- Slides
- Design
website: https://www.presentations.ai/
---
