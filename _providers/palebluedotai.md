---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: OpenAI-, Anthropic- and Gemini-compatible inference gateway. One API key and one base URL route requests across 131 listed models from 22 vendors, with cross-provider failover, prompt caching and per-
  name: PBD TokenRouter Inference API
  slug: pbd-tokenrouter-inference-api
- description: Administrative API for holders of a Management Key, covering API key listing/enable/disable, per-key spend quota, personal and organization wallet balances, and paginated or CSV usage-log export. Nine
  name: PBD TokenRouter Management API
  slug: pbd-tokenrouter-management-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/palebluedotai/security/palebluedotai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/palebluedotai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.palebluedot.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tokenrouter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tokenrouter.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.tokenrouter.com/docs/management-api-documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tokenrouter.com/docs/tokenrouter-feature-guide/
- group: company
  title: ''
  type: Blog
  url: https://www.tokenrouter.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tokenrouter.com/models/
- group: start
  title: ''
  type: Login
  url: https://www.tokenrouter.com/console
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tokenrouter.com/docs/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tokenrouter.com/docs/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.tokenrouter.com/contact-us/
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/XX57FY8S9X
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TokenRouter-Tools
- group: operate
  href: https://artifacts.apis.io/palebluedotai/changelog/palebluedotai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/palebluedotai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/palebluedotai/security/palebluedotai-trust-center.yml
  title: ''
  type: Compliance
  url: security/palebluedotai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/palebluedotai/security/palebluedotai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/palebluedotai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/palebluedotai/authentication/palebluedotai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/palebluedotai-authentication.yml
- group: design
  href: https://artifacts.apis.io/palebluedotai/errors/palebluedotai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/palebluedotai-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/palebluedotai/rate-limits/palebluedotai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/palebluedotai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/palebluedotai/plans/palebluedotai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/palebluedotai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/palebluedotai/conventions/palebluedotai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/palebluedotai-conventions.yml
- group: design
  href: https://artifacts.apis.io/palebluedotai/conformance/palebluedotai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/palebluedotai-conformance.yml
- group: design
  href: https://artifacts.apis.io/palebluedotai/data-model/palebluedotai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/palebluedotai-data-model.yml
- group: build
  href: https://artifacts.apis.io/palebluedotai/packages/palebluedotai-packages.yml
  title: ''
  type: Packages
  url: packages/palebluedotai-packages.yml
- group: agent
  href: https://artifacts.apis.io/palebluedotai/llms/palebluedotai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/palebluedotai-llms.txt
- group: other
  href: https://artifacts.apis.io/palebluedotai/compliance/palebluedotai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/palebluedotai-compliance.yml
created: '2026-08-26'
description: PaleBlueDot AI is a Palo Alto, California headquartered AI compute and intelligence platform that supplies GPU infrastructure, dedicated clusters and model access at scale. Its developer-facing product is PBD TokenRouter (www.tokenrouter.com), a unified AI model gateway that fronts 131 currently listed models from 22 vendors behind a single API key and four wire formats - OpenAI Chat Completions, OpenAI Responses, Anthropic Messages and Google Gemini generateContent - alongside image, audio and video generation endpoints. TokenRouter layers cross-provider routing and failover, prompt caching, per-key spend quotas, organization-level usage analytics and a stated Zero Data Retention policy on top of those models, and publishes a documented Management API for API key, quota, wallet and usage-log administration. The TokenRouter platform is operated by Artemis Tokenrouter Inc.
finops:
- has_sources: true
  method: derived
  name: PaleBlueDot.AI Finops
  primary_unit: 1m tokens
  service_category: ''
  slug: palebluedotai-finops
  template: false
image: https://www.palebluedot.ai/figma/pbd-home/logo.png
layout: provider
modified: '2026-08-26'
name: PaleBlueDot.AI
nav: Providers
network: true
overview: 'PaleBlueDot.AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Machine Learning, LLM, Inference, and API Gateway.


  PaleBlueDot.AI''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, support, changelog, and 20 more developer resources.'
plans:
- name: PaleBlueDot.AI Plans Pricing
  plan_count: 7
  slug: palebluedotai-plans-pricing
- name: PaleBlueDot.AI Price Estimates
  plan_count: 0
  slug: palebluedotai-price-estimates
random_paper: 11
rate_limits:
- limit_count: 10
  name: PaleBlueDot.AI Rate Limits
  slug: palebluedotai-rate-limits
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 42.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.0
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 43.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/palebluedotai/palebluedotai-2026-09-02T150903.png
security:
- kind: authentication
  name: PaleBlueDot.AI Authentication
  slug: palebluedotai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PaleBlueDot.AI Domain Security
  slug: palebluedotai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: PaleBlueDot.AI Trust Center
  slug: palebluedotai-trust-center
  summary_line: ISO/IEC 27001, SOC 2, SOC 3
slug: palebluedotai
tags:
- Artificial Intelligence
- Machine Learning
- LLM
- Inference
- API Gateway
- GPU
- Cloud Computing
- Model Routing
- Compute
- Company
website: https://www.palebluedot.ai/
---
