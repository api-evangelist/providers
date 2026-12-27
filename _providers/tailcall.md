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
  - '{''url'': ''https://tailcall.run'', ''status'': 301, ''note'': ''declared website redirects to https://forgecode.dev/ — a different registrable domain (tailcall.run -> forgecode.dev), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: High-performance GraphQL runtime for composing multiple upstream REST, gRPC, and GraphQL APIs into a unified GraphQL schema. Configuration-driven via declarative .graphql files with @server, @http, @u
  name: Tailcall GraphQL Runtime
  slug: tailcall-graphql-runtime
- description: ForgeCode is the commercial CLI coding harness product from Tailcall Inc, positioned as an AI-enabled programming assistant supporting 300+ models (Claude, GPT, Grok, Gemini, Deepseek, and more). Prov
  name: ForgeCode API (Tailcall Inc)
  slug: forgecode-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/tailcall/security/tailcall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tailcall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tailcall.run
- group: docs
  title: ''
  type: Documentation
  url: https://tailcall.run/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/tailcallhq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tailcall
- group: company
  title: ''
  type: Blog
  url: https://forgecode.dev/blog/
- group: other
  title: ''
  type: X
  url: https://x.com/tailcallhq
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/kRZBPpkgwq
- group: commercial
  href: https://artifacts.apis.io/tailcall/plans/tailcall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tailcall-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tailcall/rate-limits/tailcall-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tailcall-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tailcall/finops/tailcall-finops.yml
  title: ''
  type: FinOps
  url: finops/tailcall-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tailcallhq/skills
created: '2026-06-13'
description: Tailcall is a high-performance GraphQL API gateway and runtime that lets developers compose multiple upstream REST, gRPC, and GraphQL APIs into a unified GraphQL schema. Built in Rust, it offers declarative configuration via .graphql files with directives for HTTP, caching, batching, and security controls. The open-source runtime (Apache 2.0) supports deployment on AWS Lambda, Cloudflare Workers, Docker, and bare metal. Tailcall Inc has subsequently shipped ForgeCode, a CLI coding harness built on the same performance-first ethos.
finops:
- has_sources: false
  method: generated
  name: Tailcall Finops
  primary_unit: ''
  service_category: ''
  slug: tailcall-finops
  template: true
graphqls:
- description: Tailcall is a high-performance GraphQL gateway and runtime built in Rust. It does not expose a fixed hosted GraphQL API endpoint — instead, it is a self-hosted runtime that developers configure and de
  name: Tailcall GraphQL API
  slug: tailcall-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tailcall.png
jsonld:
- class_count: 32
  name: Tailcall Context
  property_count: 11
  slug: tailcall-context
layout: provider
modified: '2026-06-13'
name: Tailcall
nav: Providers
network: true
overview: 'Tailcall is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, API Gateway, GraphQL Runtime, REST, and gRPC.


  The Tailcall catalog on APIs.io includes 1 JSON-LD context.


  Tailcall''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Tailcall Plans Pricing
  plan_count: 4
  slug: tailcall-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Tailcall Rate Limits
  slug: tailcall-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 25.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 52.4
    developer_ergonomics: 13.3
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 24.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tailcall/tailcall-2026-06-20T194904.png
security:
- kind: domain-security
  name: Tailcall Domain Security
  slug: tailcall-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: tailcall
tags:
- GraphQL
- API Gateway
- GraphQL Runtime
- REST
- gRPC
- Rust
- Open Source
- API Composition
- Caching
- Batching
website: https://tailcall.run
---
