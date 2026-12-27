---
access_model:
  confidence: high
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - https://paramark.com/pricing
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Paramark's production API, offered as a feature of the Advanced and Enterprise tiers. The service is live and answers anonymously at GET /healthz (HTTP 200 {"status":"ok"}) and is a FastAPI applicatio
  name: Paramark API
  slug: paramark-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/paramark/security/paramark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paramark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paramark.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://paramark.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://paramark.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paramark.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paramark-inc
- group: start
  title: ''
  type: Login
  url: https://signin.paramark.com/
- group: agent
  href: https://artifacts.apis.io/paramark/well-known/paramark-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paramark-well-known.yml
- group: auth
  href: https://artifacts.apis.io/paramark/authentication/paramark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paramark-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paramark/scopes/paramark-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/paramark-scopes.yml
- group: other
  href: https://artifacts.apis.io/paramark/well-known/paramark-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/paramark-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/paramark/conformance/paramark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paramark-conformance.yml
- group: auth
  href: https://artifacts.apis.io/paramark/security/paramark-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paramark-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/paramark/plans/paramark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paramark-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paramark/rate-limits/paramark-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paramark-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/paramark/packages/paramark-packages.yml
  title: ''
  type: Packages
  url: packages/paramark-packages.yml
- group: agent
  href: https://artifacts.apis.io/paramark/llms/paramark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paramark-llms.txt
- group: other
  href: https://artifacts.apis.io/paramark/privacy/paramark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paramark-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paramark/compliance/paramark-compliance.yml
  title: ''
  type: Attestations
  url: compliance/paramark-compliance.yml
created: '2026-07-17'
description: 'Paramark is a marketing measurement and forecasting platform that helps growth and finance teams understand the true incremental impact of their marketing spend. Founded in 2022 by Pranav Piyush and Pete Belknap and backed by Greylock, Paramark combines incrementality testing, marketing mix modeling (MMM), and scenario planning in one place, augmented by human growth advisors and AI agents. Rather than relying on last-touch attribution, the platform uses statistics and machine learning to quantify each channel''s incremental contribution across search, social, TV, and out-of-home, giving marketers defensible ROI numbers to bring to their finance teams. Paramark maintains an open-source Marketing Mix Modeling workbench and forks of the major MMM libraries under its paramark-inc GitHub organization. Paramark runs a production API at api.paramark.com, but publishes no developer portal and no public contract: its FastAPI-generated OpenAPI, /docs and /redoc all answer HTTP 401 behind
  an HTTP Basic challenge, and API access is sold as a feature of the Advanced ($150k/yr) and Enterprise ($220k/yr) tiers, where MCP servers are listed as coming soon. What Paramark does publish anonymously and machine-readably is its identity layer: full OpenID Connect and OAuth 2.0 authorization server metadata at signin.paramark.com, with PKCE, device code and dynamic client registration.'
image: https://framerusercontent.com/images/V0dFY5kITNK8vNXgA2K3xW0y6k.png
layout: provider
modified: '2026-08-12'
name: Paramark
nav: Providers
network: true
overview: 'Paramark is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Application, Marketing, Analytics, and Measurements.


  Paramark''s developer surface includes pricing, engineering blog, authentication, and 16 more developer resources.'
plans:
- name: Paramark Plans Pricing
  plan_count: 3
  slug: paramark-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Paramark Rate Limits
  slug: paramark-rate-limits
scopes:
- name: Paramark Scopes
  scope_count: 4
  slug: paramark-scopes
  summary_line: 4 scopes · authorization_code/client_credentials/refresh_token/urn:ietf:params:oauth:grant-type:device_code
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    base: 26.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.32
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 28.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paramark/paramark-2026-08-07T191427.png
security:
- kind: authentication
  name: Paramark Authentication
  slug: paramark-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Paramark Domain Security
  slug: paramark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Paramark Trust Center
  slug: paramark-trust-center
  summary_line: trust center published
slug: paramark
tags:
- Company
- Application
- Marketing
- Analytics
- Measurements
- Marketing Mix Modeling
- Incrementality
- Advertising
- Artificial Intelligence
website: https://paramark.com/
---
