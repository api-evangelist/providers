---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/gatebull/plans/gatebull-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gatebull-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gatebull/changelog/gatebull-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gatebull-changelog.yml
- group: agent
  href: https://artifacts.apis.io/gatebull/llms/gatebull-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gatebull-llms.txt
- group: other
  href: https://artifacts.apis.io/gatebull/hosts/gatebull-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gatebull-hosts.yml
- group: other
  href: https://artifacts.apis.io/gatebull/vendors/gatebull-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gatebull-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gatebull/security/gatebull-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gatebull-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gatebull.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://gatebull.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.gatebull.io/user/signup
- group: start
  title: ''
  type: Login
  url: https://app.gatebull.io/user/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gatebull.io/terminos-y-condiciones-en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gatebull.io/politica-de-privacidad-en/
- group: company
  title: ''
  type: Blog
  url: https://gatebull.io/category/technology-en/
- group: operate
  title: ''
  type: ChangeLog
  url: https://gatebull.io/category/release-notes/
- group: operate
  title: ''
  type: Support
  url: https://gatebull.io/contact/
- group: start
  title: ''
  type: GettingStarted
  url: https://gatebull.io/api-quality-guides-videos-amp-tutoriales/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gatebull
- group: agent
  title: ''
  type: LLMsTxt
  url: https://gatebull.io/llms.txt
coverage:
  checked: '2026-11-25'
  detail: GateBull sells a Git-based APIOps/governance SaaS (app.gatebull.io is a SPA that answers its login shell for every path, including /openapi.json); its site, docs category and release notes describe the product and name no public API, SDK or MCP endpoint of its own.
  evidence:
  - status: 200
    url: https://gatebull.io/
  - status: 200
    url: https://app.gatebull.io/openapi.json
  - status: 200
    url: https://gatebull.io/docs/
  - status: 0
    url: https://api.gatebull.io/
  reason: no-developer-program
  state: none
created: '2026-11-25'
description: GateBull (formerly APIQuality; apiquality.io now redirects to gatebull.io) is a Git-based APIOps and governance platform that enforces standards, detects vulnerabilities and scores quality across APIs, MCP servers, AI agents, microservices and skills, with lifecycles for OpenAPI, AsyncAPI, MCP and agents that deploy to API managers and gateways such as Apigee, Kong, Tyk, WSO2, APISIX and AWS API Gateway. It is a SaaS product with free, business and enterprise plans; it does not publish a public API of its own.
image: https://gatebull.io/wp-content/uploads/2026/11/gatebull-og-home-1200x630-1.png
layout: provider
modified: '2026-11-25'
name: GateBull
nav: Providers
network: true
overview: 'GateBull is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, API Governance, APIOps, API Testing, and API Lifecycle.


  GateBull''s developer surface includes changelog, pricing, signup flow, engineering blog, support, getting-started guide, and 12 more developer resources.'
plans:
- name: GateBull Plans Pricing
  plan_count: 4
  slug: gatebull-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 21.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gatebull/gatebull-2026-12-08T211432.png
security:
- kind: domain-security
  name: GateBull Domain Security
  slug: gatebull-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gatebull
tags:
- Company
- API Governance
- APIOps
- API Testing
- API Lifecycle
- MCP
- API Security
website: https://gatebull.io/
---
