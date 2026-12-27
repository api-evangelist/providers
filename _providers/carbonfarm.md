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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: partial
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
  score: 42.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://cms.int.carbonfarm.app
  baseurl_source: declared
  description: Image typed files can be dynamically resized and transformed to fit any need.
  name: CarbonFarm Assets API
  slug: carbonfarm-assets-api
- baseURL: https://cms.int.carbonfarm.app
  baseurl_source: declared
  description: All data within the platform is private by default. The public role can be configured to expose data without authentication, or you can pass an access token to the API to access private data.
  name: CarbonFarm Authentication API
  slug: carbonfarm-authentication-api
- baseURL: https://cms.int.carbonfarm.app
  baseurl_source: declared
  description: Files can be saved in any given location. Directus has a powerful assets endpoint that can be used to generate thumbnails for images on the fly.
  name: CarbonFarm Files API
  slug: carbonfarm-files-api
- baseURL: https://cms.int.carbonfarm.app
  baseurl_source: declared
  description: The Items API from CarbonFarm — 2 operation(s) for items.
  name: CarbonFarm Items API
  slug: carbonfarm-items-api
- baseURL: https://cms.int.carbonfarm.app
  baseurl_source: declared
  description: The ItemsPost API from CarbonFarm — 2 operation(s) for itemspost.
  name: CarbonFarm Items Post API
  slug: carbonfarm-itemspost-api
- baseURL: https://cms.int.carbonfarm.app
  baseurl_source: declared
  description: Access to where Directus runs. Allows you to make sure your server has everything needed to run the platform, and check what kind of latency we're dealing with.
  name: CarbonFarm Server API
  slug: carbonfarm-server-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/carbonfarm/overlays/carbonfarm-cms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/carbonfarm-cms-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.carbonfarm.tech
- group: company
  title: ''
  type: Blog
  url: https://carbonfarm.tech/posts
- group: operate
  title: ''
  type: Support
  url: https://carbonfarm.tech/contact
- group: start
  title: ''
  type: Login
  url: https://app.carbonfarm.tech
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carbonfarm.tech/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carbonfarmtech
- group: auth
  href: https://artifacts.apis.io/carbonfarm/authentication/carbonfarm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carbonfarm-authentication.yml
- group: agent
  href: https://artifacts.apis.io/carbonfarm/well-known/carbonfarm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carbonfarm-well-known.yml
- group: design
  href: https://artifacts.apis.io/carbonfarm/conventions/carbonfarm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/carbonfarm-conventions.yml
- group: design
  href: https://artifacts.apis.io/carbonfarm/errors/carbonfarm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/carbonfarm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/carbonfarm/data-model/carbonfarm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/carbonfarm-data-model.yml
- group: design
  href: https://artifacts.apis.io/carbonfarm/conformance/carbonfarm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carbonfarm-conformance.yml
- group: design
  href: https://artifacts.apis.io/carbonfarm/lifecycle/carbonfarm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/carbonfarm-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/carbonfarm/plans/carbonfarm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carbonfarm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/carbonfarm/rate-limits/carbonfarm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carbonfarm-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/carbonfarm/mcp/carbonfarm-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/carbonfarm-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/carbonfarm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/carbonfarm/llms/carbonfarm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carbonfarm-llms.txt
- group: auth
  href: https://artifacts.apis.io/carbonfarm/security/carbonfarm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbonfarm-domain-security.yml
- group: other
  href: https://artifacts.apis.io/carbonfarm/privacy/carbonfarm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carbonfarm-privacy-policy.yml
created: '2026-08-17'
description: 'CarbonFarm Technology is a French climate-tech company (registered in Nanterre, SIREN 912160389) that uses satellite imagery and proprietary machine-learning models to monitor, measure and verify greenhouse-gas reductions in rice production. Rice accounts for roughly 12% of global methane emissions, and practices such as Alternate Wetting and Drying can cut paddy methane substantially — but conventional MRV depends on self-declared practices recorded in paper logbooks, which is expensive to collect from smallholders and open to fraud. CarbonFarm detects water-management and straw-management practices remotely at paddy level, estimates baseline and project emissions with validated models, and verifies additionality, at a fraction of the cost of ground-based MRV. Customers and partners named publicly include Mars Food, Tilda, Beneo, Amru Rice, Vida Energy, Fortune Rice, Ostrom Climate, Core Carbon X, the Sustainable Rice Platform, UNDP, Danone, Rikolto, Cornell University, IRRI
  and Regrow Ag. CarbonFarm operates no developer program: there is no developer portal, API reference, SDK or public API product, and the client platform sits behind an Auth0 organization login. The one machine-readable contract it publishes is the Directus headless CMS behind its marketing website.'
graphqls:
- description: 'generated: ''2026-08-17'''
  name: CarbonFarm CMS — GraphQL schema
  slug: carbonfarm-cms-graphql
image: https://carbonfarm.tech/opengraph-image.png?opengraph-image.d25adc5b.png
layout: provider
modified: '2026-08-17'
name: CarbonFarm
nav: Providers
network: true
overview: 'CarbonFarm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Assets API, Authentication API, Files API, and 3 more. Tagged areas include Company, Climate Tech, Carbon Credits, Agriculture, and MRV.


  The CarbonFarm catalog on APIs.io includes 1 Spectral governance ruleset.


  CarbonFarm''s developer surface includes engineering blog, support, authentication, and 18 more developer resources.'
plans:
- name: CarbonFarm Plans Pricing
  plan_count: 0
  slug: carbonfarm-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: CarbonFarm Rate Limits
  slug: carbonfarm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: CarbonFarm API Rules
  rule_count: 50
  severity_counts:
    error: 44
    hint: 0
    info: 5
    warn: 1
  slug: carbonfarm-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.42
  coverage:
    artifact_dirs: 24
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 53.0
    developer_ergonomics: 20.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 31.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/carbonfarm/carbonfarm-2026-09-02T145013.png
security:
- kind: authentication
  name: CarbonFarm Authentication
  slug: carbonfarm-authentication
  summary_line: apiKey/openIdConnect · 3 schemes
- kind: domain-security
  name: CarbonFarm Domain Security
  slug: carbonfarm-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Query the CarbonFarm CMS over GraphQL
  slug: carbonfarm-query-cms-graphql
  url: https://artifacts.apis.io/carbonfarm/skills/carbonfarm-query-cms-graphql.md
- name: Read CarbonFarm news posts from the CMS
  slug: carbonfarm-read-news-posts
  url: https://artifacts.apis.io/carbonfarm/skills/carbonfarm-read-news-posts.md
slug: carbonfarm
tags:
- Company
- Climate Tech
- Carbon Credits
- Agriculture
- MRV
- Satellite Imagery
- Remote Sensing
- Machine Learning
- Sustainability
- Content Management
website: https://www.carbonfarm.tech
---
