---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Liquid M Agentic Access
  operation_count: 7
  slug: liquid-m-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 2
apis:
- baseURL: https://platform.liquidm.com
  baseurl_source: declared
  description: The Ads API from Liquid M — 1 operation(s) for ads.
  name: Liquid M Ads API
  slug: liquid-m-ads-api
- baseURL: https://platform.liquidm.com
  baseurl_source: declared
  description: Auth token issuance for the Reporting API.
  name: Liquid M Authentication API
  slug: liquid-m-authentication-api
- baseURL: https://platform.liquidm.com
  baseurl_source: declared
  description: The Budgets API from Liquid M — 1 operation(s) for budgets.
  name: Liquid M Budgets API
  slug: liquid-m-budgets-api
- baseURL: https://platform.liquidm.com
  baseurl_source: declared
  description: The Campaigns API from Liquid M — 1 operation(s) for campaigns.
  name: Liquid M Campaigns API
  slug: liquid-m-campaigns-api
- baseURL: https://platform.liquidm.com
  baseurl_source: declared
  description: Visual report queries across dimensions and metrics.
  name: Liquid M Reporting API
  slug: liquid-m-reporting-api
artifact_total: 20
collections:
- collection_type: open
  name: LiquidM Management Ads API
  slug: open-liquid-m-ads-api
- collection_type: open
  name: LiquidM Management Ads Authentication API
  slug: open-liquid-m-authentication-api
- collection_type: open
  name: LiquidM Management Ads Budgets API
  slug: open-liquid-m-budgets-api
- collection_type: open
  name: LiquidM Management Ads Campaigns API
  slug: open-liquid-m-campaigns-api
- collection_type: open
  name: LiquidM Management Ads Reporting API
  slug: open-liquid-m-reporting-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.equativ.com/blog
- group: agent
  href: https://artifacts.apis.io/liquid-m/agentic-access/liquid-m-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/liquid-m-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/liquid-m/overlays/liquid-m-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/liquid-m-management-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/liquidm/liquidm-reporting-api-client/issues
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/liquidm
- group: company
  title: ''
  type: Website
  url: https://liquidm.com
- group: start
  title: ''
  type: Portal
  url: https://platform.liquidm.com
- group: start
  title: ''
  type: SignUp
  url: https://platform.liquidm.com
- group: auth
  href: https://artifacts.apis.io/liquid-m/authentication/liquid-m-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liquid-m-authentication.yml
- group: design
  href: https://artifacts.apis.io/liquid-m/conventions/liquid-m-conventions.yml
  title: ''
  type: Conventions
  url: conventions/liquid-m-conventions.yml
- group: design
  href: https://artifacts.apis.io/liquid-m/errors/liquid-m-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/liquid-m-problem-types.yml
- group: design
  href: https://artifacts.apis.io/liquid-m/lifecycle/liquid-m-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/liquid-m-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/liquid-m/conformance/liquid-m-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liquid-m-conformance.yml
- group: design
  href: https://artifacts.apis.io/liquid-m/vocabulary/liquid-m-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/liquid-m-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/liquid-m/data-model/liquid-m-data-model.yml
  title: ''
  type: DataModel
  url: data-model/liquid-m-data-model.yml
- group: build
  href: https://artifacts.apis.io/liquid-m/packages/liquid-m-packages.yml
  title: ''
  type: Packages
  url: packages/liquid-m-packages.yml
- group: build
  href: https://artifacts.apis.io/liquid-m/packages/liquid-m-packages.yml
  title: ''
  type: SDKs
  url: packages/liquid-m-packages.yml
- group: build
  href: https://artifacts.apis.io/liquid-m/examples/liquid-m-visual-report-response.json
  title: ''
  type: Examples
  url: examples/liquid-m-visual-report-response.json
- group: docs
  href: https://artifacts.apis.io/liquid-m/json-schema/liquid-m-visual-report.json
  title: ''
  type: JSONSchema
  url: json-schema/liquid-m-visual-report.json
- group: auth
  href: https://artifacts.apis.io/liquid-m/security/liquid-m-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquid-m-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/liquid-m/mcp/liquid-m-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/liquid-m-mcp.yml
- group: agent
  href: https://artifacts.apis.io/liquid-m/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/liquid-m/llms/liquid-m-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liquid-m-llms.txt
- group: other
  href: https://artifacts.apis.io/liquid-m/overlays/liquid-m-reporting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/liquid-m-reporting-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/liquid-m/plans/liquid-m-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liquid-m-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/liquid-m/rate-limits/liquid-m-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/liquid-m-rate-limits.yml
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/liquidm/liquidm-reporting-api-client/blob/master/README.md
created: '2026-07-17'
description: 'LiquidM Technology GmbH is a Berlin-based demand-side platform for programmatic advertising, founded in 2013 and backed early by Earlybird, later Bertelsmann-owned, and acquired by Smart AdServer — now Equativ — in December 2019. Its platform at platform.liquidm.com exposes two developer surfaces: a Reporting API that returns the same data as the platform''s Visual Reports UI, split across more than thirty dimensions (campaign, ad, site, domain, device, geo, audience) and thirty-plus metrics (impressions, bids, bid requests, clicks, CTR, win rate, eCPM, conversion funnels, video quartiles); and a campaign Management API covering campaigns, budgets and ads. LiquidM publishes a first-party MIT-licensed JavaScript client for the Management API and an example Ruby client for the Reporting API from a 100-repo public GitHub organization, neither released to a package registry. Both APIs remain live and authenticate, but the published surface has fallen well behind the deployed one:
  probing confirms fifteen live v1 collections against the three the client documents, and an entirely undocumented v2 generation that answers in JSON:API. The liquidm.com marketing domain no longer serves HTTPS — its certificate expired in July 2026 — and over plain HTTP redirects to Equativ.'
examples:
- key_count: 3
  name: Liquid M Visual Report Response
  slug: liquid-m-visual-report-response
image: https://avatars.githubusercontent.com/u/5937978?v=4
json_schemas:
- name: LiquidM Visual Report
  property_count: 3
  slug: liquid-m-visual-report
layout: provider
modified: '2026-10-06'
name: Liquid M
nav: Providers
network: true
overview: 'Liquid M publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Ads API, Authentication API, Budgets API, and 2 more. Tagged areas include Company, Advertising, AdTech, DSP, and Programmatic Advertising.


  The Liquid M catalog on APIs.io includes 1 Spectral governance ruleset.


  Liquid M''s developer surface includes engineering blog, developer portal, signup flow, authentication, code examples, API reference, and 21 more developer resources.'
plans:
- name: Liquid M Plans Pricing
  plan_count: 0
  slug: liquid-m-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Liquid M Rate Limits
  slug: liquid-m-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Liquid M API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: liquid-m-rules
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.84
  coverage:
    artifact_dirs: 29
    catalog_earned: 46.5
    catalog_earned_first_party: 5.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 33.3
    contract_quality: 17.4
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 24.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/liquid-m/liquid-m-2026-07-25T225318.png
security:
- kind: authentication
  name: Liquid M Authentication
  slug: liquid-m-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Liquid M Domain Security
  slug: liquid-m-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Launch a LiquidM campaign
  slug: liquid-m-launch-campaign
  url: https://artifacts.apis.io/liquid-m/skills/liquid-m-launch-campaign.md
- name: Run a LiquidM Visual Report
  slug: liquid-m-run-visual-report
  url: https://artifacts.apis.io/liquid-m/skills/liquid-m-run-visual-report.md
slug: liquid-m
tags:
- Company
- Advertising
- AdTech
- DSP
- Programmatic Advertising
- Mobile Advertising
- Reporting
- Analytics
- Campaign Management
- OpenRTB
website: https://liquidm.com
---
