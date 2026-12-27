---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 23.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.merqube.com
  baseurl_source: declared
  conformant_ops: 1
  description: The helper API from MerQube — 14 operation(s) for helper.
  name: MerQube Helper API
  slug: merqube-helper-api
- baseURL: https://api.merqube.com
  baseurl_source: declared
  conformant_ops: 0
  description: tickers for various providers
  name: MerQube Identifier API
  slug: merqube-identifier-api
- baseURL: https://api.merqube.com
  baseurl_source: declared
  description: APIs for MerQube Indices
  name: MerQube Index API
  slug: merqube-index-api
- baseURL: https://api.merqube.com
  baseurl_source: declared
  description: Equity securities (legacy non secapi)
  name: MerQube Legacy Equity Security API
  slug: merqube-legacy-equity-security-api
- baseURL: https://api.merqube.com
  baseurl_source: declared
  description: Option Pricing APIs
  name: MerQube Options API
  slug: merqube-options-api
- baseURL: https://api.merqube.com
  baseurl_source: declared
  conformant_ops: 0
  description: list of portfolio handlers
  name: MerQube Portfolio Handler API
  slug: merqube-portfolio-handler-api
- baseURL: https://api.merqube.com
  baseurl_source: declared
  conformant_ops: 0
  description: securities
  name: MerQube Security API
  slug: merqube-security-api
- baseURL: https://api.merqube.com
  baseurl_source: declared
  conformant_ops: 0
  description: lists of securities
  name: MerQube Security List API
  slug: merqube-security-list-api
- baseURL: https://api.merqube.com
  baseurl_source: declared
  conformant_ops: 0
  description: The MerQube API API from MerQube — 1 operation(s) for merqube api.
  name: MerQube MerQube API
  slug: merqube-merqube-api-api
artifact_total: 19
common:
- group: auth
  href: https://artifacts.apis.io/merqube/security/merqube-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merqube-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://merqube.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://merqube.stoplight.io/
- group: docs
  title: ''
  type: Documentation
  url: https://merqube.stoplight.io/
- group: docs
  title: ''
  type: APIReference
  url: https://www.merqube.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://merqube.stoplight.io/docs/api/p6s6m4p35ehfv-authentication
- group: operate
  title: ''
  type: Support
  url: https://support.merqube.com/
- group: company
  title: ''
  type: Blog
  url: https://merqube.com/news/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/merqube
- group: start
  title: ''
  type: SignUp
  url: https://merqube.com/register
- group: start
  title: ''
  type: Login
  url: https://merqube.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://merqube.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://merqube.com/privacy-notice
- group: operate
  title: ''
  type: Contact
  url: https://merqube.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://merqube.com/faqs
- group: other
  title: ''
  type: Governance
  url: https://merqube.com/governance
- group: docs
  href: https://artifacts.apis.io/merqube/openapi/_original/merqube-api-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/merqube-api-openapi.json
- group: auth
  href: https://artifacts.apis.io/merqube/authentication/merqube-authentication.yml
  title: ''
  type: Authentication
  url: authentication/merqube-authentication.yml
- group: design
  href: https://artifacts.apis.io/merqube/conventions/merqube-conventions.yml
  title: ''
  type: Conventions
  url: conventions/merqube-conventions.yml
- group: design
  href: https://artifacts.apis.io/merqube/errors/merqube-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/merqube-problem-types.yml
- group: design
  href: https://artifacts.apis.io/merqube/data-model/merqube-data-model.yml
  title: ''
  type: DataModel
  url: data-model/merqube-data-model.yml
- group: other
  href: https://artifacts.apis.io/merqube/overlays/merqube-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/merqube-api-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/merqube/conformance/merqube-conformance.yml
  title: ''
  type: Conformance
  url: conformance/merqube-conformance.yml
- group: design
  href: https://artifacts.apis.io/merqube/lifecycle/merqube-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/merqube-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/merqube/packages/merqube-packages.yml
  title: ''
  type: Packages
  url: packages/merqube-packages.yml
- group: build
  href: https://artifacts.apis.io/merqube/packages/merqube-packages.yml
  title: ''
  type: SDKs
  url: packages/merqube-packages.yml
- group: build
  href: https://artifacts.apis.io/merqube/cli/merqube-cli.yml
  title: ''
  type: CLI
  url: cli/merqube-cli.yml
- group: operate
  href: https://artifacts.apis.io/merqube/rate-limits/merqube-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/merqube-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/merqube/plans/merqube-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/merqube-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/merqube/changelog/merqube-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/merqube-changelog.yml
- group: start
  href: https://artifacts.apis.io/merqube/sandbox/merqube-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/merqube-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/merqube/llms/merqube-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/merqube-llms.txt
- group: agent
  href: https://artifacts.apis.io/merqube/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/merqube/terms/merqube-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/merqube-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/merqube/privacy/merqube-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/merqube-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/merqube/eligibility/merqube-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/merqube-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/merqube/ai-preferences/merqube-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/merqube-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/merqube/data-license/merqube-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/merqube-data-license.yml
created: '2026-08-25'
description: 'MerQube is an index technology company that designs, calculates and administers rules-based investment strategies and custom indices for banks, asset managers and ETF issuers. Its cloud-native platform is API-first: the public MerQube API (api.merqube.com) exposes an IndexAPI for creating, editing, running and deleting index manifests, target portfolios, index documents and identifiers, and a SecAPI for retrieving security metrics, index levels, portfolios and statistics across equities, futures, options and MerQube indices. The company publishes a link-resolved OpenAPI 3.1 description from the API host itself, a browsable rendering at merqube.com/api, a Stoplight documentation portal, and a first-party Apache-2.0 Python client library on PyPI and GitHub.'
finops:
- has_sources: true
  method: derived
  name: MerQube Finops
  primary_unit: ''
  service_category: ''
  slug: merqube-finops
  template: true
image: https://merqube.com/MerQube_Favicon_apple-touch-icon.png
layout: provider
modified: '2026-09-16'
name: MerQube
nav: Providers
network: true
overview: 'MerQube publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Helper API, Identifier API, Index API, and 6 more. Tagged areas include Company, Financial Services, Index Data, Market Data, and Capital Markets.


  The MerQube catalog on APIs.io includes 1 Spectral governance ruleset.


  MerQube''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, FAQ, and 31 more developer resources.'
plans:
- name: MerQube Plans Pricing
  plan_count: 0
  slug: merqube-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: MerQube Rate Limits
  slug: merqube-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: MerQube API Rules
  rule_count: 51
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 6
  slug: merqube-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.6
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.05
  coverage:
    artifact_dirs: 36
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 51.1
    developer_ergonomics: 71.5
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 40.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/merqube/merqube-2026-09-02T150527.png
security:
- kind: authentication
  name: MerQube Authentication
  slug: merqube-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MerQube Domain Security
  slug: merqube-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: merqube-discover-public-indices
  slug: merqube-discover-public-indices
  url: https://artifacts.apis.io/merqube/skills/merqube-discover-public-indices.md
- name: merqube-rehearse-index-creation
  slug: merqube-rehearse-index-creation
  url: https://artifacts.apis.io/merqube/skills/merqube-rehearse-index-creation.md
- name: merqube-retrieve-index-levels
  slug: merqube-retrieve-index-levels
  url: https://artifacts.apis.io/merqube/skills/merqube-retrieve-index-levels.md
- name: merqube-update-target-portfolio
  slug: merqube-update-target-portfolio
  url: https://artifacts.apis.io/merqube/skills/merqube-update-target-portfolio.md
slug: merqube
tags:
- Company
- Financial Services
- Index Data
- Market Data
- Capital Markets
- Investment Strategies
- Asset Management
- ETFs
- Structured Products
- Quantitative Finance
- OpenAPI
website: https://merqube.com/
---
