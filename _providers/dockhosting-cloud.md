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
    cli: half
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public, read-only JSON endpoint that powers the DockHosting status page: it reports the overall platform state, the state of each platform service (API gateway, deployments, databases, applications, u'
  name: DockHosting Status API
  slug: dockhosting-status-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/dockhosting-cloud/plans/dockhosting-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dockhosting-cloud-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/dockhosting-cloud/cli/dockhosting-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/dockhosting-cloud-cli.yml
- group: operate
  href: https://artifacts.apis.io/dockhosting-cloud/changelog/dockhosting-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dockhosting-cloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/dockhosting-cloud/conventions/dockhosting-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dockhosting-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/dockhosting-cloud/lifecycle/dockhosting-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dockhosting-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dockhosting-cloud/conformance/dockhosting-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dockhosting-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dockhosting-cloud/llms/dockhosting-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dockhosting-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/dockhosting-cloud/hosts/dockhosting-cloud-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dockhosting-cloud-hosts.yml
- group: build
  href: https://artifacts.apis.io/dockhosting-cloud/integrations/dockhosting-cloud-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dockhosting-cloud-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dockhosting-cloud/vendors/dockhosting-cloud-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dockhosting-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/dockhosting-cloud/packages/dockhosting-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/dockhosting-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/dockhosting-cloud/packages/dockhosting-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/dockhosting-cloud-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dockhosting.dev
- group: company
  title: ''
  type: Website
  url: https://dockhosting.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dockhosting.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dockhosting.dev/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://dockhosting.dev/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://dockhosting.dev/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://dockhosting.dev/status
- group: start
  title: ''
  type: SignUp
  url: https://app.dockhosting.dev/register
- group: start
  title: ''
  type: Login
  url: https://app.dockhosting.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dockhosting.dev/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dockhosting.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://docs.dockhosting.dev/docs/account/support
- group: company
  title: ''
  type: Blog
  url: https://blog.dockhosting.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dockhosting
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dock-hosting
- group: auth
  href: https://artifacts.apis.io/dockhosting-cloud/security/dockhosting-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dockhosting-cloud-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dockhosting.dev/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://dockhosting.dev/privacy
created: '2026-12-23'
description: 'DockHosting (DockHosting Inc.) is a developer-first platform-as-a-service: run `dock deploy` or push from GitHub and it detects the stack (Node.js, Python, Go, Ruby, PHP, Laravel, WordPress, Spring Boot, static sites or any Dockerfile), builds an image and runs it in a container with automatic HTTPS on a free <name>.dockhosting.cloud subdomain or a custom domain. Managed PostgreSQL, MySQL, MariaDB, MongoDB, Redis and ClickHouse databases sit on a private network next to the apps, hosted in eu-central-1 (Frankfurt). Developers drive it through the dashboard and the first-party `dock` CLI; the only documented public API is a read-only system status endpoint. Note: this record was harvested from the A2A registry under the name Movoa, an AI video generator (movoa.ai) whose agent card is merely hosted on a dockhosting.cloud customer subdomain; Movoa is a separate company and is not profiled here.'
image: https://dockhosting.dev/opengraph-image?910fe4cfe652c0fa
layout: provider
modified: '2026-12-23'
name: DockHosting
nav: Providers
network: true
overview: 'DockHosting is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Platform-as-a-Service, Hosting, Cloud, and Database.


  DockHosting''s developer surface includes CLI, changelog, documentation, getting-started guide, pricing, signup flow, support, and 23 more developer resources.'
plans:
- name: DockHosting Plans Pricing
  plan_count: 4
  slug: dockhosting-cloud-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: DockHosting Rate Limits
  slug: dockhosting-cloud-rate-limits
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    base: 36.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.7
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DockHosting Domain Security
  slug: dockhosting-cloud-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dockhosting-cloud
tags:
- Company
- Platform-as-a-Service
- Hosting
- Cloud
- Database
- Deployment
- Containers
- CLI
- Developer Tools
website: https://dockhosting.cloud/
---
