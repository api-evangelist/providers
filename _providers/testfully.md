---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/testfully/integrations/testfully-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/testfully-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/testfully/plans/testfully-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/testfully-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/testfully/cli/testfully-cli.yml
  title: ''
  type: CLI
  url: cli/testfully-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://testfully.io/trust/
- group: other
  href: https://artifacts.apis.io/testfully/hosts/testfully-hosts.yml
  title: ''
  type: Hosts
  url: hosts/testfully-hosts.yml
- group: other
  href: https://artifacts.apis.io/testfully/vendors/testfully-vendors.yml
  title: ''
  type: Vendors
  url: vendors/testfully-vendors.yml
- group: build
  href: https://artifacts.apis.io/testfully/packages/testfully-packages.yml
  title: ''
  type: SDKs
  url: packages/testfully-packages.yml
- group: build
  href: https://artifacts.apis.io/testfully/packages/testfully-packages.yml
  title: ''
  type: Packages
  url: packages/testfully-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://testfully.io/security/
- group: auth
  href: https://artifacts.apis.io/testfully/security/testfully-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/testfully-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/testfully/security/testfully-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/testfully-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://testfully.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.testfully.io/
- group: start
  title: ''
  type: Login
  url: https://app.testfully.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://testfully.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://testfully.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://testfully.io/terms-conditions/
- group: company
  title: ''
  type: Blog
  url: https://testfully.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://testfully.io/changelog/
- group: operate
  title: ''
  type: Roadmap
  url: https://testfully.featurebase.app/
- group: operate
  title: ''
  type: StatusPage
  url: https://testfully.io/status/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.testfully.io/docs/core-concepts
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/testfully/
created: '2026-11-25'
description: Testfully is an API client and testing platform positioned as a Postman alternative, offering a desktop and web API client with offline and cloud workspaces, collection runner, request chaining, scripts, environments, Git integration, API monitoring with alerts, and a Node.js CLI (@testfully/cli) for running exported requests in CI/CD. It does not publish a public API of its own.
image: https://testfully.io/favicon.ico
layout: provider
modified: '2026-11-25'
name: Testfully
nav: Providers
network: true
overview: 'Testfully is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include API Client, API Testing, API Monitoring, Developer Tools, and CI/CD.


  Testfully''s developer surface includes CLI, documentation, pricing, engineering blog, changelog, getting-started guide, and 17 more developer resources.'
plans:
- name: Testfully Plans Pricing
  plan_count: 3
  slug: testfully-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 26.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.89
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Testfully Domain Security
  slug: testfully-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Testfully Trust Center
  slug: testfully-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: testfully
tags:
- API Client
- API Testing
- API Monitoring
- Developer Tools
- CI/CD
- Company
website: https://testfully.io/
---
