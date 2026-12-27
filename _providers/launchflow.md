---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 1
apis:
- description: LaunchFlow provides a developer platform API for managing resources, environments, and deployments.
  name: LaunchFlow API
  slug: launchflow-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/launchflow/hosts/launchflow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/launchflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/launchflow/vendors/launchflow-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/launchflow-vendors.yml
- group: build
  href: https://artifacts.apis.io/launchflow/packages/launchflow-packages.yml
  title: ''
  type: SDKs
  url: packages/launchflow-packages.yml
- group: build
  href: https://artifacts.apis.io/launchflow/packages/launchflow-packages.yml
  title: ''
  type: Packages
  url: packages/launchflow-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/launchflow
- group: auth
  href: https://artifacts.apis.io/launchflow/security/launchflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.launchflow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.launchflow.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.launchflow.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.launchflow.com/docs/get-started/axum
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.launchflow.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.launchflow.com/terms
created: '2026-12-20'
description: LaunchFlow provides a developer platform that simplifies building, deploying, and managing cloud applications. It offers tools for infrastructure as code, automated CI/CD pipelines, and seamless integration with major cloud providers. The service targets developers and DevOps teams seeking to accelerate product delivery while maintaining security and scalability. LaunchFlow’s platform includes a CLI, web dashboard, and API endpoints for managing resources, environments, and deployments, aiming to reduce operational overhead and improve developer productivity.
image: https://www.launchflow.com/og-custom-ai-tools.png
layout: provider
modified: '2026-12-20'
name: LaunchFlow
nav: Providers
network: true
overview: 'LaunchFlow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, DevOps, Platform, CI/CD, and Infrastructure as Code.


  LaunchFlow''s developer surface includes documentation, API reference, getting-started guide, and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.05
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LaunchFlow Domain Security
  slug: launchflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: launchflow
tags:
- Cloud
- DevOps
- Platform
- CI/CD
- Infrastructure as Code
- Company
website: https://www.launchflow.com/
---
