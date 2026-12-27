---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: three_quarters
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Backend API of the Pluralith dashboard that the open-source Pluralith CLI authenticates against with an API key to verify keys, organisations and projects and to log CI and local diagram runs. Plurali
  name: Pluralith API
  slug: pluralith-api
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/pluralith/cli/pluralith-cli.yml
  title: ''
  type: CLI
  url: cli/pluralith-cli.yml
- group: commercial
  href: https://artifacts.apis.io/pluralith/plans/pluralith-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pluralith-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pluralith/changelog/pluralith-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pluralith-changelog.yml
- group: auth
  href: https://artifacts.apis.io/pluralith/authentication/pluralith-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pluralith-authentication.yml
- group: other
  href: https://artifacts.apis.io/pluralith/hosts/pluralith-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pluralith-hosts.yml
- group: build
  href: https://artifacts.apis.io/pluralith/integrations/pluralith-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pluralith-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pluralith/vendors/pluralith-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pluralith-vendors.yml
- group: build
  href: https://artifacts.apis.io/pluralith/packages/pluralith-packages.yml
  title: ''
  type: SDKs
  url: packages/pluralith-packages.yml
- group: build
  href: https://artifacts.apis.io/pluralith/packages/pluralith-packages.yml
  title: ''
  type: Packages
  url: packages/pluralith-packages.yml
- group: auth
  href: https://artifacts.apis.io/pluralith/security/pluralith-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pluralith-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pluralith.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pluralith.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pluralith.com/docs/category/get-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pluralith
- group: start
  title: ''
  type: Login
  url: https://app.pluralith.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pluralith.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pluralith.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pluralith.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://reddit.com/r/Pluralith
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pluralith
created: '2026-12-23'
description: Pluralith provides a tool that visualizes Terraform infrastructure directly from a codebase. It runs terraform plan in CI pipelines, generates diagrams posted as pull‑request comments, and tracks change history, drift detection, cost data via Infracost, and compliance information via Regula. The service is aimed at teams that need automated infrastructure documentation and visual insight.
image: http://www.pluralith.com/og-image.png
layout: provider
modified: '2026-12-23'
name: Pluralith
nav: Providers
network: true
overview: 'Pluralith is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Terraform, Drift Detection, Cost Management, Compliance, and Documentation.


  Pluralith''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, support, and 13 more developer resources.'
plans:
- name: Pluralith Plans Pricing
  plan_count: 2
  slug: pluralith-plans-pricing
random_paper: 21
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 30.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.6
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 66.1
    operational_transparency: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pluralith Authentication
  slug: pluralith-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pluralith Domain Security
  slug: pluralith-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pluralith
tags:
- Terraform
- Drift Detection
- Cost Management
- Compliance
- Documentation
website: https://www.pluralith.com
---
