---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the Weav.ai Decisioning Platform, exposing document, folder, form, agent, workflow, action, and chat services used to build agentic insurance decisioning flows. Authenticated with a Beare
  name: Weav.ai Decisioning Platform API
  slug: weavai-decisioning-platform-api
artifact_total: 4
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://weav.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/weav/plans/weav-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weav-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://weav.ai/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://weav.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://weav-ai.github.io/
- group: docs
  title: ''
  type: Documentation
  url: https://weav-ai.github.io/
- group: docs
  title: ''
  type: APIReference
  url: https://weav-ai.github.io/docs/platform/intro
- group: company
  title: ''
  type: Blog
  url: https://weav.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/weav-ai
- group: operate
  title: ''
  type: Support
  url: https://weav.ai/contact-us
- group: build
  href: https://artifacts.apis.io/weav/packages/weav-packages.yml
  title: ''
  type: Packages
  url: packages/weav-packages.yml
- group: build
  href: https://artifacts.apis.io/weav/packages/weav-packages.yml
  title: ''
  type: SDKs
  url: packages/weav-packages.yml
- group: auth
  href: https://artifacts.apis.io/weav/authentication/weav-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weav-authentication.yml
- group: design
  href: https://artifacts.apis.io/weav/conventions/weav-conventions.yml
  title: ''
  type: Conventions
  url: conventions/weav-conventions.yml
- group: agent
  href: https://artifacts.apis.io/weav/llms/weav-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weav-llms.txt
- group: agent
  href: https://artifacts.apis.io/weav/mcp/weav-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/weav-mcp.yml
- group: auth
  href: https://artifacts.apis.io/weav/security/weav-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weav-domain-security.yml
created: '2026-07-17'
description: Weav.ai is an AI-native decisioning platform for property & casualty (P&C) insurance, applying agentic AI and document intelligence across underwriting, premium audit, and claims. The platform pairs pre-configured, line-of-business knowledge graphs and scorecards with an agentic decision engine and human-in-the-loop review, delivered through an API-first, no-code architecture that integrates with existing insurance systems. Developers integrate via a documented REST surface (documents, folders, forms, agents, workflows, actions, and chat services) and a first-party Python developer library (weavaidev) published through the weav-ai GitHub organization, authenticated with a Bearer token against a per-tenant environment host. Weav.ai is backed by Sierra Ventures and is a member of the Guidewire Insurtech Vanguards program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/weav.png
layout: provider
modified: '2026-10-06'
name: Weav
nav: Providers
network: true
overview: 'Weav is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Insurance, Insurtech, and Underwriting.


  Weav''s developer surface includes pricing, documentation, API reference, engineering blog, support, authentication, and 11 more developer resources.'
plans:
- name: Weav Plans Pricing
  plan_count: 3
  slug: weav-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 16.6
      score: 6.6
      weight: 0.15
    base: 22.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.89
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 20.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/weav/weav-2026-09-02T170522.png
security:
- kind: authentication
  name: Weav Authentication
  slug: weav-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Weav Domain Security
  slug: weav-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: weav
tags:
- Company
- Artificial Intelligence
- Insurance
- Insurtech
- Underwriting
- Premium Audit
- Claims
- Document AI
- Property and Casualty
- Decisioning
website: https://weav.ai/
---
