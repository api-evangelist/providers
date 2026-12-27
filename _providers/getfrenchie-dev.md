---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: API for Frenchie tools and MCP, documented at the provider's Docs site.
  name: Frenchie API
  slug: frenchie-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/getfrenchie-dev/plans/getfrenchie-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getfrenchie-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/getfrenchie-dev/changelog/getfrenchie-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getfrenchie-dev-changelog.yml
- group: agent
  href: https://artifacts.apis.io/getfrenchie-dev/llms/getfrenchie-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getfrenchie-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/getfrenchie-dev/hosts/getfrenchie-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getfrenchie-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/getfrenchie-dev/vendors/getfrenchie-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getfrenchie-dev-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.getfrenchie.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.getfrenchie.dev/docs/method
- group: auth
  href: https://artifacts.apis.io/getfrenchie-dev/security/getfrenchie-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getfrenchie-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getfrenchie.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.getfrenchie.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://www.getfrenchie.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getfrenchie.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getfrenchie.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getfrenchie.dev/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.getfrenchie.dev/register
- group: start
  title: ''
  type: Login
  url: https://www.getfrenchie.dev/login
coverage:
  detail: Provider docs are public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after exhaustive probing.
  evidence:
  - status: 404
    url: https://api.getfrenchie.dev/openapi.json
  - status: 404
    url: https://api.getfrenchie.dev/openapi.yaml
  - status: 404
    url: https://api.getfrenchie.dev/swagger.json
  - status: 404
    url: https://api.getfrenchie.dev/v1/openapi.json
  - status: 404
    url: https://api.getfrenchie.dev/api-docs
  - status: 404
    url: https://api.getfrenchie.dev/docs
  - status: 404
    url: https://api.getfrenchie.dev/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: LAB94 Co., Ltd. builds narrow, high‑impact AI agent workflow tools. Their flagship product Frenchie combines the Frenchie Method with the Frenchie Kit MCP tools for OCR, transcription, file extraction, and image generation, enabling product teams to move from requirement to release using AI agents. The company focuses on delivering specialized, developer‑friendly solutions for AI‑driven automation and content processing.
image: https://www.getfrenchie.dev/opengraph-image-pwu6ef?cb2acf9c4088a57f
layout: provider
modified: '2026-11-09'
name: LAB94 Co., Ltd.
nav: Providers
network: true
overview: 'LAB94 Co., Ltd. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Tools, OCR, Transcription, and Content Extraction.


  LAB94 Co., Ltd.''s developer surface includes changelog, getting-started guide, documentation, engineering blog, pricing, signup flow, and 10 more developer resources.'
plans:
- name: LAB94 Co., Ltd. Plans Pricing
  plan_count: 1
  slug: getfrenchie-dev-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 23.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.67
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getfrenchie-dev/getfrenchie-dev-2026-12-08T212052.png
security:
- kind: domain-security
  name: LAB94 Co., Ltd. Domain Security
  slug: getfrenchie-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getfrenchie-dev
tags:
- Artificial Intelligence
- Tools
- OCR
- Transcription
- Content Extraction
website: https://getfrenchie.dev/
---
