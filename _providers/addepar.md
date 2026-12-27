---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JSON:API-based REST API for portfolio management, transactions, positions, the ownership graph (entities/groups), attributes, benchmarks, files, jobs, billing, reporting, and administration on the Add
  name: Addepar API
  slug: addepar-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/addepar/hosts/addepar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/addepar-hosts.yml
- group: build
  href: https://artifacts.apis.io/addepar/integrations/addepar-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/addepar-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/addepar/vendors/addepar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/addepar-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://addepar.com/product-overview/sandbox
- group: operate
  href: https://artifacts.apis.io/addepar/rate-limits/addepar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/addepar-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://addepar.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.addepar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.addepar.com/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://developers.addepar.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.addepar.com/docs/get-setup
- group: start
  title: ''
  type: SignUp
  url: https://info.addepar.com/api-signup-list.html
- group: company
  title: ''
  type: Blog
  url: https://addepar.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://addepar.com/newsroom
- group: operate
  title: ''
  type: HelpCenter
  url: https://learn.addepar.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Addepar
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.addepar.com/docs/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://addepar.com/legal/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://addepar.com/integrations
- group: auth
  href: https://artifacts.apis.io/addepar/security/addepar-trust-center.yml
  title: ''
  type: Compliance
  url: security/addepar-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/addepar/security/addepar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/addepar-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/addepar/security/addepar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/addepar-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/addepar/well-known/addepar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/addepar-well-known.yml
- group: agent
  href: https://artifacts.apis.io/addepar/llms/addepar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/addepar-llms.txt
- group: commercial
  href: https://artifacts.apis.io/addepar/terms/addepar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/addepar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/addepar/privacy/addepar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/addepar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/addepar/eligibility/addepar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/addepar-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/addepar/data-license/addepar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/addepar-data-license.yml
coverage:
  checked: '2026-11-11'
  detail: Addepar documents its JSON:API REST endpoints only in ReadMe guide pages on developers.addepar.com (/reference redirects to /docs/welcome and /openapi.json is 404), with no published OpenAPI, AsyncAPI or other contract.
  evidence:
  - status: 404
    url: https://developers.addepar.com/openapi.json
  - status: 302
    url: https://developers.addepar.com/reference
  - status: 200
    url: https://developers.addepar.com/docs/urls.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Addepar is a wealth-management technology and data platform for investment portfolio management, analysis, and reporting used by family offices, RIAs, private banks, and wealth managers. Its REST API follows the JSON:API specification (application/vnd.api+json) and exposes portfolio, transactions, positions, entities, groups, attributes, benchmarks, files, jobs, roles, teams, and users resources across Portfolio, Ownership Graph, and Admin workflows. Access is secured with HTTP Basic authentication (API key/secret plus an Addepar-Firm header) or an OAuth 2.0 authorization-code flow with granular scopes. Addepar was surfaced as a portfolio company of 8VC and Craft Ventures and enriched into the API Evangelist network.
image: https://addepar.com/assets/img/addepar-1642605908.jpg
layout: provider
modified: '2026-11-11'
name: Addepar
nav: Providers
network: true
overview: 'Addepar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Wealth Management, Portfolio Management, and Investment Management.


  Addepar''s developer surface includes sandbox, documentation, API reference, getting-started guide, signup flow, engineering blog, and 21 more developer resources.'
plans:
- name: Addepar Plans Pricing
  plan_count: 0
  slug: addepar-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Addepar Rate Limits
  slug: addepar-rate-limits
scopes:
- name: Addepar Scopes
  scope_count: 22
  slug: addepar-scopes
  summary_line: 22 scopes · authorizationCode
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    base: 37.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.73
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 52.3
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 39.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/addepar/addepar-2026-07-25T181615.png
security:
- kind: authentication
  name: Addepar Authentication
  slug: addepar-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Addepar Domain Security
  slug: addepar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Addepar Trust Center
  slug: addepar-trust-center
  summary_line: SOC 2 Type II, SOC 3
slug: addepar
tags:
- Company
- Fintech
- Wealth Management
- Portfolio Management
- Investment Management
- Financial Data
- Family Offices
- RIA
- JSON:API
- REST
website: https://addepar.com
---
