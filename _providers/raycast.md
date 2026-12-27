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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://developers.raycast.com
  baseurl_source: spec
  description: The primary developer interface - the @raycast/api npm package. A strongly typed TypeScript/Node SDK (installed via `npm i @raycast/api`) providing React UI components (List, Detail, Form, Grid, Actio
  name: Raycast Extension API (SDK)
  slug: raycast-extension-api-sdk
- baseURL: https://developers.raycast.com
  baseurl_source: spec
  description: AI access surfaced through the SDK via `AI.ask(prompt)` - no API keys or HTTP endpoint required. Routes prompts across 80+ models from OpenAI, Anthropic, Google, Mistral, Groq, Perplexity, and xAI beh
  name: Raycast AI API
  slug: raycast-ai-api
- description: The Raycast Store distributes community and partner extensions. Publishing is done via the `ray` CLI and a pull request to the github.com/raycast/extensions monorepo; there is no documented public RES
  name: Raycast Store
  slug: raycast-store
artifact_total: 8
collections:
- collection_type: open
  name: Raycast Extension API (SDK)
  slug: open-raycast
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.raycast.com/pricing
- group: auth
  href: https://artifacts.apis.io/raycast/security/raycast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raycast-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/raycast
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/raycast
- group: company
  title: ''
  type: Website
  url: https://www.raycast.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.raycast.com/
- group: commercial
  href: https://artifacts.apis.io/raycast/plans/raycast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/raycast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/raycast/rate-limits/raycast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/raycast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/raycast/finops/raycast-finops.yml
  title: ''
  type: FinOps
  url: finops/raycast-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.raycast.com/blog
created: '2026-06-20'
description: Raycast is a macOS (and Windows, in beta) productivity launcher that ships an extensions platform, built-in AI, and a Store. Its developer surface is the @raycast/api TypeScript/Node SDK used to build extensions with React - a client-side library, not a public HTTP REST API. Capabilities such as AI, Storage, OAuth, and Preferences are exposed as SDK modules invoked from inside extensions rather than as standalone web endpoints.
finops:
- has_sources: true
  method: generated
  name: Raycast Finops
  primary_unit: ''
  service_category: Productivity and Collaboration
  slug: raycast-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/raycast.png
layout: provider
modified: '2026-06-20'
name: Raycast
nav: Providers
network: true
overview: 'Raycast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Extension API (SDK), AI API, and 1 more. Tagged areas include Productivity, Launcher, Extensions, SDK, and Artificial Intelligence.


  Raycast''s developer surface includes pricing, documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Raycast Plans Pricing
  plan_count: 15
  slug: raycast-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: Raycast Rate Limits
  slug: raycast-rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 28.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 26.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/raycast/raycast-2026-06-20T192715.png
security:
- kind: domain-security
  name: Raycast Domain Security
  slug: raycast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: raycast
tags:
- Productivity
- Launcher
- Extensions
- SDK
- Artificial Intelligence
- macOS
website: https://www.raycast.com
---
