---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.conektto.io/blog
- group: company
  title: ''
  type: Website
  url: https://www.conektto.io/
- group: auth
  href: https://artifacts.apis.io/conektto/security/conektto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conektto-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.conektto.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.conektto.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.conektto.io/fundamentals/getting-set-up
- group: operate
  title: ''
  type: FAQ
  url: https://www.conektto.io/faqs
- group: operate
  title: ''
  type: Support
  url: https://www.conektto.io/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.conektto.io/fundamentals/conektto-license-model
- group: commercial
  href: https://artifacts.apis.io/conektto/plans/conektto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conektto-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/conektto/llms/conektto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conektto-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.conektto.io/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.conektto.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Conektto
- group: operate
  title: ''
  type: Contact
  url: https://www.conektto.io/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/conektto-inc
- group: other
  title: ''
  type: Product Hunt
  url: https://www.producthunt.com/products/conektto-api-first-design-studio
- group: commercial
  href: https://artifacts.apis.io/conektto/terms/conektto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conektto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conektto/privacy/conektto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conektto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conektto/eligibility/conektto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conektto-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/conektto/ai-preferences/conektto-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/conektto-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/conektto/data-license/conektto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conektto-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: Conektto sells an AI-assisted API design and test workbench that CONSUMES OpenAPI and ships none of its own — the complete 16-page GitBook docs set (served, and indexed by a real /llms.txt) covers only the SaaS UI, and every spec path probed on the marketing, docs and app hosts 404'd; the app host app.conektto.io additionally refused every TCP connection on 443 and 80 on 2026-09-05, and www.conektto.io/pricing now 404s.
  evidence:
  - status: 200
    url: https://docs.conektto.io/llms.txt
  - status: 404
    url: https://www.conektto.io/openapi.json
  - status: 404
    url: https://docs.conektto.io/openapi.json
  - status: 0
    url: https://app.conektto.io/signin
  - status: 404
    url: https://www.conektto.io/pricing
  reason: no-developer-program
  state: none
created: '2025-01-08'
description: Conektto is an AI-assisted API design and lifecycle platform that helps teams design, simulate, generate, test, and deploy APIs. The platform bundles a Design Studio (NLP-driven contract design), an Autonomous Test Studio (mocking, test generation, test data, and performance testing), a Hybrid API Orchestrator, and an enterprise SDLC workspace. Conektto is delivered as a hosted SaaS workbench with a free Community Edition and a Pro Plan; it does not currently publish a public, self-service developer API for programmatic access to the Design Studio. Customer integrations are surfaced through the SaaS UI, GitHub workspace integrations, and custom enterprise engagements.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/conektto.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.conektto.io over HTTP; 3 tools listed.
  name: Conektto MCP Server
  slug: conektto
modified: '2026-10-06'
name: Conektto
nav: Providers
network: true
overview: 'Conektto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, API Design, API Lifecycle, API Testing, and Contract Testing.


  Conektto''s developer surface includes engineering blog, developer portal, documentation, getting-started guide, FAQ, support, pricing, and 15 more developer resources.'
plans:
- name: Conektto Plans Pricing
  plan_count: 3
  slug: conektto-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 27.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.33
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 37.2
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 26.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conektto/conektto-2026-06-20T174848.png
security:
- kind: domain-security
  name: Conektto Domain Security
  slug: conektto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: conektto
tags:
- Artificial Intelligence
- API Design
- API Lifecycle
- API Testing
- Contract Testing
- Mocking
- Platform
website: https://www.conektto.io/
---
