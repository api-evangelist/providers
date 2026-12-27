---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Multi-tenant analytics software built for development teams with embeddable widgets, APIs, connectors, and secure deployment in your cloud.
  name: Qrvey API
  slug: qrvey-api
artifact_total: 4
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qrvey.com/privacy-statement-us/
- group: operate
  href: https://artifacts.apis.io/qrvey/changelog/qrvey-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qrvey-changelog.yml
- group: auth
  href: https://artifacts.apis.io/qrvey/authentication/qrvey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qrvey-authentication.yml
- group: other
  href: https://artifacts.apis.io/qrvey/hosts/qrvey-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qrvey-hosts.yml
- group: other
  href: https://artifacts.apis.io/qrvey/vendors/qrvey-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/qrvey-vendors.yml
- group: build
  href: https://artifacts.apis.io/qrvey/packages/qrvey-packages.yml
  title: ''
  type: SDKs
  url: packages/qrvey-packages.yml
- group: build
  href: https://artifacts.apis.io/qrvey/packages/qrvey-packages.yml
  title: ''
  type: Packages
  url: packages/qrvey-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://qrvey.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://qrvey.com/team/
- group: operate
  title: ''
  type: ChangeLog
  url: https://partners.qrvey.com/docs/release-notes/release-and-upgrade-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://partners.qrvey.com/docs/8.6/getting-started/intro-to-qrvey
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qrvey
- group: auth
  href: https://artifacts.apis.io/qrvey/security/qrvey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qrvey-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qrvey.com
- group: docs
  title: ''
  type: Documentation
  url: https://qrvey.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://qrvey.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://qrvey.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qrvey.com/terms-of-service/
coverage:
  checked: '2026-12-24'
  detail: Developers page returns HTML without any OpenAPI/Swagger spec links
  evidence:
  - status: 200
    url: https://qrvey.com/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Qrvey provides an AI‑native embedded analytics platform designed for SaaS companies. It offers multi‑tenant data pipelines, AI‑driven insights, customizable dashboards, and a comprehensive set of APIs and webhooks for programmatic access. The solution supports a wide range of data sources, including databases, data warehouses, and cloud storage, enabling developers to embed analytics, visualizations, and automated workflows directly into their applications. Qrvey emphasizes security, scalability, and white‑labeling to match product branding, and it operates on a flat‑rate pricing model for unlimited tenants and users.
image: https://qrvey.com/images/brand/og-default.png
layout: provider
modified: '2026-12-20'
name: Qrvey
nav: Providers
network: true
overview: 'Qrvey is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Embedded, Software-as-a-Service, Artificial Intelligence, and Data Integration.


  Qrvey''s developer surface includes changelog, authentication, getting-started guide, documentation, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Qrvey Plans Pricing
  plan_count: 0
  slug: qrvey-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 22.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.04
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 60.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Qrvey Authentication
  slug: qrvey-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Qrvey Domain Security
  slug: qrvey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qrvey
tags:
- Analytics
- Embedded
- Software-as-a-Service
- Artificial Intelligence
- Data Integration
website: https://qrvey.com
---
