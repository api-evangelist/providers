---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Preview MCP server (Streamable HTTP, path /api/commerce/mcp on an origin supplied by Empirical) that lets an OAuth-authorized customer agent read membership offerings, search and book blood-test appoi
  name: Empirical MCP (Commerce Preview)
  slug: empirical-mcp
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/empirical-health/integrations/empirical-health-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/empirical-health-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/empirical-health/plans/empirical-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/empirical-health-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/empirical-health/conventions/empirical-health-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/empirical-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/empirical-health/conventions/empirical-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/empirical-health-conventions.yml
- group: start
  href: https://artifacts.apis.io/empirical-health/sandbox/empirical-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/empirical-health-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/empirical-health/authentication/empirical-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/empirical-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/empirical-health/scopes/empirical-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/empirical-health-scopes.yml
- group: design
  href: https://artifacts.apis.io/empirical-health/lifecycle/empirical-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/empirical-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/empirical-health/errors/empirical-health-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/empirical-health-error-codes.yml
- group: design
  href: https://artifacts.apis.io/empirical-health/conformance/empirical-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/empirical-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/empirical-health/well-known/empirical-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/empirical-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/empirical-health/hosts/empirical-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/empirical-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/empirical-health/vendors/empirical-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/empirical-health-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.empirical.health/
- group: auth
  href: https://artifacts.apis.io/empirical-health/security/empirical-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/empirical-health-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://www.empirical.health/about
- group: company
  title: ''
  type: Blog
  url: https://www.empirical.health/blog
- group: operate
  title: ''
  type: Support
  url: https://help.empirical.health/
- group: start
  title: ''
  type: SignUp
  url: https://app.empirical.health/blood-test
- group: start
  title: ''
  type: Login
  url: https://app.empirical.health/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.empirical.health/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.empirical.health/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EmpiricalHealth
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/EmpiricalHealth/EmpiricalMcp
- group: other
  title: ''
  type: DeveloperPreview
  url: https://www.empirical.health/products/muse-connector/
created: '2026-12-15'
description: Empirical Health is a Y Combinator-backed preventive heart health company. Members order a blood test through its web and mobile apps, visit a partner testing site to track a broad panel of biomarkers such as ApoB, Lp(a), cholesterol, liver, kidney and metabolic markers, and receive heart attack risk estimates, custom nutrition plans and personalized medical care. It also publishes an MCP commerce preview with integration documentation on GitHub and a developer-preview Muse connector exposing its meal and lab-location finders.
image: https://www.empirical.health/og.jpg
layout: provider
modified: '2026-12-15'
name: Empirical Health
nav: Providers
network: true
overview: 'Empirical Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Heart Health, Preventive Care, and Blood Testing.


  Empirical Health''s developer surface includes sandbox, authentication, engineering blog, support, signup flow, documentation, and 19 more developer resources.'
plans:
- name: Empirical Health Plans Pricing
  plan_count: 1
  slug: empirical-health-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Empirical Health Rate Limits
  slug: empirical-health-rate-limits
scopes:
- name: Empirical Health Scopes
  scope_count: 2
  slug: empirical-health-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 12.1
      score: 23.9
      weight: 0.15
    base: 24.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.21
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.7
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Empirical Health Authentication
  slug: empirical-health-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Empirical Health Domain Security
  slug: empirical-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: empirical-health
tags:
- Company
- Healthcare
- Heart Health
- Preventive Care
- Blood Testing
- Biomarkers
- Digital Health
- MCP
website: https://www.empirical.health/
---
