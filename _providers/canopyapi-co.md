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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Canopy API provides Amazon product data via REST, GraphQL, and MCP interfaces. Documentation is hosted at docs.canopyapi.co.
  name: Canopy API
  slug: canopy-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/canopyapi-co/authentication/canopyapi-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/canopyapi-co-authentication.yml
- group: agent
  href: https://artifacts.apis.io/canopyapi-co/llms/canopyapi-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/canopyapi-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/canopyapi-co/well-known/canopyapi-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/canopyapi-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/canopyapi-co/hosts/canopyapi-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/canopyapi-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/canopyapi-co/vendors/canopyapi-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/canopyapi-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.canopyapi.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.canopyapi.co/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.canopyapi.co/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/canopy-api
- group: company
  title: ''
  type: Blog
  url: https://www.canopyapi.co/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.canopyapi.co/
- group: auth
  href: https://artifacts.apis.io/canopyapi-co/security/canopyapi-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canopyapi-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://canopyapi.co/
- group: commercial
  href: https://artifacts.apis.io/canopyapi-co/terms/canopyapi-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/canopyapi-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/canopyapi-co/privacy/canopyapi-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/canopyapi-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/canopyapi-co/eligibility/canopyapi-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/canopyapi-co-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/canopyapi-co/ai-preferences/canopyapi-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/canopyapi-co-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/canopy-api/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/canopy-api/canopy-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://canopyapi.co/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-30'
  detail: Docs site renders via Next.js and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.canopyapi.co/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-30'
description: Canopy API provides developers with real-time Amazon product data, including pricing, reviews, and sales estimates, via REST, GraphQL, and MCP interfaces. The service offers a single API key to access comprehensive product information without the need for web scraping, supporting AI agents and applications. It targets developers building e‑commerce tools, price‑tracking services, and market analysis platforms, delivering up to 100 free requests for new users and scalable plans for higher volume.
image: https://www.canopyapi.co/api/og
layout: provider
modified: '2026-10-30'
name: canopyapi-co
nav: Providers
network: true
overview: 'canopyapi-co is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Amazon, Data, E-Commerce, and Pricing.


  canopyapi-co''s developer surface includes authentication, engineering blog, documentation, and 17 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 22.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.28
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/canopyapi-co/canopyapi-co-2026-11-03T123132.png
security:
- kind: authentication
  name: canopyapi-co Authentication
  slug: canopyapi-co-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: canopyapi-co Domain Security
  slug: canopyapi-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: canopyapi-co
tags:
- Company
- Amazon
- Data
- E-Commerce
- Pricing
website: https://canopyapi.co/
---
