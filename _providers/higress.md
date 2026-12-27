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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Higress is a next-generation cloud-native API gateway that provides intelligent routing, traffic management, authentication, and observability capabilities for microservices architectures.
  name: Higress
  slug: higress
- description: The Higress Console API provides a RESTful management interface for configuring and administering a running Higress gateway instance. It supports management of ingress routes, service sources, TLS cer
  name: Higress Console API
  slug: higress-console-api
- description: Higress AI Gateway extends the core Higress gateway with AI-specific capabilities including LLM proxy routing, multi-provider support for OpenAI-compatible APIs, prompt templating, token-based rate li
  name: Higress AI Gateway
  slug: higress-ai-gateway
- description: The Higress Wasm Plugin API provides a WebAssembly-based extension interface for developing and deploying custom plugins on the Higress gateway. Plugins can be written in Go, Rust, C++, or any languag
  name: Higress Wasm Plugin API
  slug: higress-wasm-plugin-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/higress/plans/higress-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/higress-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/higress/rate-limits/higress-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/higress-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/higress/finops/higress-finops.yml
  title: ''
  type: FinOps
  url: finops/higress-finops.yml
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/higress-group/higress/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/higress-group/higress/blob/main/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/alibaba/higress/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/higress/security/higress-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/higress-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://higress.io/en-us/
- group: docs
  title: ''
  type: Documentation
  url: https://higress.io/en-us/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://higress.io/en-us/docs/user/quickstart
- group: company
  title: ''
  type: Blog
  url: https://higress.io/en-us/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/alibaba/higress/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alibaba
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/alibaba/higress
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/alibaba/higress/issues
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/higress
- group: agent
  title: ''
  type: LlmsText
  url: https://higress.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/higress/terms/higress-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/higress-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/higress/data-license/higress-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/higress-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/higress-group/HiRoute
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/higress-group/issue-spec
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/higress-group/ai-gateway-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/higress-group/himarket
created: '2026-03-16'
description: Higress is a cloud-native API gateway built on Istio and Envoy, providing enterprise-grade API gateway capabilities including traffic management, security, observability, and AI plugin support. It is an open-source project under the CNCF ecosystem.
finops:
- has_sources: false
  method: generated
  name: Higress Finops
  primary_unit: request
  service_category: API
  slug: higress-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/higress.png
layout: provider
modified: '2026-04-28'
name: Higress
nav: Providers
network: true
overview: 'Higress is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Gateway, Cloud-Native, Istio, and Kubernetes.


  Higress'' developer surface includes documentation, getting-started guide, engineering blog, changelog, and 19 more developer resources.'
plans:
- name: Higress Plans Pricing
  plan_count: 3
  slug: higress-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Higress Rate Limits
  slug: higress-rate-limits
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    - against: base
      contribution: 5.81
      facet: open_source
      score: 75.0
      weight: 0.1
    base: 16.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.24
  coverage:
    artifact_dirs: 12
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 60.7
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 75.0
  previous_composite: 21.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/higress/higress-2026-06-20T182735.png
security:
- kind: domain-security
  name: Higress Domain Security
  slug: higress-domain-security
  summary_line: TLSv1.3
slug: higress
tags:
- API Gateway
- Cloud-Native
- Istio
- Kubernetes
website: https://higress.io/en-us/
---
