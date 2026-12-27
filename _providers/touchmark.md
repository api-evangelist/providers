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
    idempotency: documented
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
  score: 11.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The pricing surface behind @touchmark/sdk - open a session per scope, emit events fire-and-forget with an idempotent event_id, and consume quality-adjusted valuations (absolute fair_price_usd per even
  name: Touchmark Sessions API
  slug: touchmark-sessions-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/touchmark/security/touchmark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/touchmark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://touchmark.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.touchmark.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.touchmark.ai/sdk/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.touchmark.ai/sdk/quickstart
- group: start
  title: ''
  type: Login
  url: https://app.touchmark.ai/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Touchmark-AI
- group: company
  title: ''
  type: XTwitter
  url: https://x.com/TouchmarkAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/touchmark-ai
- group: build
  href: https://artifacts.apis.io/touchmark/packages/touchmark-packages.yml
  title: ''
  type: Packages
  url: packages/touchmark-packages.yml
- group: build
  href: https://artifacts.apis.io/touchmark/packages/touchmark-packages.yml
  title: ''
  type: SDKs
  url: packages/touchmark-packages.yml
- group: agent
  href: https://artifacts.apis.io/touchmark/well-known/touchmark-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/touchmark-well-known.yml
- group: agent
  href: https://artifacts.apis.io/touchmark/mcp/touchmark-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/touchmark-mcp.yml
- group: agent
  href: https://artifacts.apis.io/touchmark/llms/touchmark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/touchmark-llms.txt
- group: design
  href: https://artifacts.apis.io/touchmark/conformance/touchmark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/touchmark-conformance.yml
- group: design
  href: https://artifacts.apis.io/touchmark/errors/touchmark-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/touchmark-error-codes.yml
- group: design
  href: https://artifacts.apis.io/touchmark/lifecycle/touchmark-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/touchmark-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/touchmark/authentication/touchmark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/touchmark-authentication.yml
- group: design
  href: https://artifacts.apis.io/touchmark/conventions/touchmark-conventions.yml
  title: ''
  type: Conventions
  url: conventions/touchmark-conventions.yml
- group: design
  href: https://artifacts.apis.io/touchmark/conventions/touchmark-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/touchmark-conventions.yml
- group: design
  href: https://artifacts.apis.io/touchmark/components/touchmark-components.yml
  title: ''
  type: Components
  url: components/touchmark-components.yml
- group: design
  href: https://artifacts.apis.io/touchmark/data-model/touchmark-data-model.yml
  title: ''
  type: DataModel
  url: data-model/touchmark-data-model.yml
created: '2026-07-17'
description: Touchmark is solving AI pricing - instead of AI being priced per token regardless of quality, Touchmark prices it by the quality, efficiency, and value of the output, so spend is fair, predictable, and tied to what you actually get. Applications emit the events they already produce (model outputs, tool calls, code diffs) with a base price, and Touchmark's out-of-band judge returns a quality-adjusted fair price for each event on a separate valuation stream. A Y Combinator Summer 2026 company founded by Ilia Bolgov and Roman Yanushevskyi in San Francisco; the TypeScript SDK (@touchmark/sdk) is in private beta.
image: https://touchmark.ai/og-image.png
layout: provider
modified: '2026-07-21'
name: Touchmark
nav: Providers
network: true
overview: 'Touchmark is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Pricing, Billing, and Monetization.


  Touchmark''s developer surface includes documentation, API reference, getting-started guide, authentication, and 18 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 19.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.67
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 18.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/touchmark/touchmark-2026-09-02T164047.png
security:
- kind: authentication
  name: Touchmark Authentication
  slug: touchmark-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Touchmark Domain Security
  slug: touchmark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: touchmark
tags:
- Company
- Artificial Intelligence
- AI Pricing
- Billing
- Monetization
- Evals
- Usage-Based Billing
- Quality Scoring
website: https://touchmark.ai
---
