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
    error_semantics: derived
    event_surface_described: verified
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
    pagination_ratio: na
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: Delos Agentic Access
  operation_count: 39
  slug: delos-agentic-access
  summary_line: 39 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://cloud.wellcube.io/api/v1
  baseurl_source: declared
  description: The actions API from Delos — 1 operation(s) for actions.
  name: Delos Actions API
  slug: delos-actions-api
- baseURL: https://cloud.wellcube.io/api/v1
  baseurl_source: declared
  description: The admin/installations API from Delos — 3 operation(s) for admin/installations.
  name: Delos Admin/installations API
  slug: delos-admin-installations-api
- baseURL: https://cloud.wellcube.io/api/v1
  baseurl_source: declared
  description: The admin/products API from Delos — 3 operation(s) for admin/products.
  name: Delos Admin/products API
  slug: delos-admin-products-api
- baseURL: https://cloud.wellcube.io/api/v1
  baseurl_source: declared
  description: The admin/products-bundles API from Delos — 1 operation(s) for admin/products-bundles.
  name: Delos Admin/products Bundles API
  slug: delos-admin-products-bundles-api
- baseURL: https://cloud.wellcube.io/api/v1
  baseurl_source: declared
  description: The admin/users API from Delos — 4 operation(s) for admin/users.
  name: Delos Admin/users API
  slug: delos-admin-users-api
- baseURL: https://cloud.wellcube.io/api/v1
  baseurl_source: declared
  description: The global API from Delos — 3 operation(s) for global.
  name: Delos Global API
  slug: delos-global-api
- baseURL: https://cloud.wellcube.io/api/v1
  baseurl_source: declared
  description: The installations API from Delos — 1 operation(s) for installations.
  name: Delos Installations API
  slug: delos-installations-api
- baseURL: https://cloud.wellcube.io/api/v1
  baseurl_source: declared
  description: The local-accounts API from Delos — 6 operation(s) for local-accounts.
  name: Delos Local Accounts API
  slug: delos-local-accounts-api
- baseURL: https://cloud.wellcube.io/api/v1
  baseurl_source: declared
  description: The products API from Delos — 1 operation(s) for products.
  name: Delos Products API
  slug: delos-products-api
- baseURL: https://cloud.wellcube.io/api/v1
  baseurl_source: declared
  description: The sessions API from Delos — 4 operation(s) for sessions.
  name: Delos Sessions API
  slug: delos-sessions-api
- baseURL: https://cloud.wellcube.io/api/v1
  baseurl_source: declared
  description: The users API from Delos — 6 operation(s) for users.
  name: Delos Users API
  slug: delos-users-api
artifact_total: 22
asyncapis:
- description: ''
  name: Delos Events
  slug: delos-events
collections:
- collection_type: open
  name: Cloud BE
  slug: open-delos-wellcube-cloud-be
common:
- group: agent
  href: https://artifacts.apis.io/delos/agentic-access/delos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/delos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/delos/security/delos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://delos.com/
- group: company
  title: ''
  type: Website
  url: https://wellcube.io/
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.wellcube.io/api/v1/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.wellcube.io/api/v1/docs/
- group: operate
  title: ''
  type: Support
  url: https://support.wellcube.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://delos.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Delos-tech
- group: start
  title: ''
  type: Login
  url: https://app.wellcube.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wellcube.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wellcube.io/privacy-policy
- group: docs
  href: https://artifacts.apis.io/delos/openapi/_original/delos-wellcube-cloud-be-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/delos-wellcube-cloud-be-openapi.yml
- group: auth
  href: https://artifacts.apis.io/delos/authentication/delos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/delos-authentication.yml
- group: design
  href: https://artifacts.apis.io/delos/conventions/delos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/delos-conventions.yml
- group: design
  href: https://artifacts.apis.io/delos/errors/delos-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/delos-error-codes.yml
- group: design
  href: https://artifacts.apis.io/delos/data-model/delos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/delos-data-model.yml
- group: design
  href: https://artifacts.apis.io/delos/conformance/delos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/delos-conformance.yml
- group: design
  href: https://artifacts.apis.io/delos/lifecycle/delos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/delos-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/delos/packages/delos-packages.yml
  title: ''
  type: Packages
  url: packages/delos-packages.yml
- group: agent
  href: https://artifacts.apis.io/delos/llms/delos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/delos-llms.txt
- group: other
  href: https://artifacts.apis.io/delos/overlays/delos-wellcube-cloud-be-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/delos-wellcube-cloud-be-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/delos/mcp/delos-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/delos-mcp.yml
- group: build
  href: https://artifacts.apis.io/delos/mcp/delos-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/delos-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/delos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/delos/plans/delos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/delos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/delos/rate-limits/delos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/delos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/delos/terms/delos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/delos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/delos/privacy/delos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/delos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/delos/eligibility/delos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/delos-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/delos/ai-preferences/delos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/delos-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/delos/data-license/delos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/delos-data-license.yml
created: '2026-08-12'
description: Delos Living LLC is a New York-based wellness real estate and technology company that applies building science and evidence-based research to indoor environments across commercial, residential, hospitality, education, senior living and transportation. Delos is the founder of the WELL Building Standard (now administered by the International WELL Building Institute) and co-founder of the Well Living Lab with Mayo Clinic. Its product line spans Intellipure advanced air purification, indoor environmental quality (IEQ) sensing, the Stay Well hospitality program, and WellCube — a connected system of localized air purifiers and multi-sensor devices for the modern office, backed by the "Cloud BE" / Darwin Cloud platform that handles installations, products, device actions and account federation.
image: https://a-us.storyblok.com/f/1016757/200x62/8b73c5475d/logo_delos_layer_1.svg
layout: provider
modified: '2026-09-16'
name: Delos
nav: Providers
network: true
overview: 'Delos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Actions API, Admin/installations API, Admin/products API, and 8 more. Tagged areas include Wellness Real Estate, Indoor Air Quality, Indoor Environmental Quality, IoT, and Smart Buildings.


  The Delos catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Delos'' developer surface includes documentation, API reference, support, engineering blog, authentication, and 27 more developer resources.'
plans:
- name: Delos Plans Pricing
  plan_count: 0
  slug: delos-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Delos Rate Limits
  slug: delos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Delos API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: delos-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.63
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 49.5
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/delos/delos-2026-08-17T080906.png
security:
- kind: authentication
  name: Delos Authentication
  slug: delos-authentication
  summary_line: apiKey/openIdConnect · 1 scheme
- kind: domain-security
  name: Delos Domain Security
  slug: delos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Authenticate against the WellCube Cloud BE API and list installations
  slug: delos-authenticate-and-list-installations
  url: https://artifacts.apis.io/delos/skills/delos-authenticate-and-list-installations.md
- name: Dispatch a WellCube device action and poll the resulting job
  slug: delos-dispatch-device-action-and-poll-job
  url: https://artifacts.apis.io/delos/skills/delos-dispatch-device-action-and-poll-job.md
- name: Invite a user to a WellCube product and manage the invitation lifecycle
  slug: delos-invite-user-to-product
  url: https://artifacts.apis.io/delos/skills/delos-invite-user-to-product.md
slug: delos
tags:
- Wellness Real Estate
- Indoor Air Quality
- Indoor Environmental Quality
- IoT
- Smart Buildings
- Building Automation
- Air Purification
- Environmental Sensors
- Commercial Real Estate
- Healthy Buildings
- Hospitality
- ESG
website: https://delos.com/
---
