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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OpenStack-compatible REST API for Platform9 Private Cloud Director, covering Keystone identity/authentication, Nova compute, Cinder block storage, Neutron networking, Glance images, and a Kubernetes s
  name: Platform9 Private Cloud Director API
  slug: platform9-private-cloud-director-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://platform9.com/feed/
- group: company
  title: ''
  type: Website
  url: http://platform9.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.platform9.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.platform9.com/private-cloud-director/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.platform9.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.platform9.com/private-cloud-director/getting-started/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.platform9.com/
- group: company
  title: ''
  type: Blog
  url: https://platform9.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/platform9
- group: commercial
  title: ''
  type: Pricing
  url: https://platform9.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://platform9.com/signup/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://platform9.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.platform9.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.platform9.com/private-cloud-director/getting-started/host-operating-system-support-matrix
- group: agent
  href: https://artifacts.apis.io/platform9/llms/platform9-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/platform9-llms.txt
- group: auth
  href: https://artifacts.apis.io/platform9/authentication/platform9-authentication.yml
  title: ''
  type: Authentication
  url: authentication/platform9-authentication.yml
- group: build
  href: https://artifacts.apis.io/platform9/cli/platform9-cli.yml
  title: ''
  type: CLI
  url: cli/platform9-cli.yml
- group: build
  href: https://artifacts.apis.io/platform9/packages/platform9-packages.yml
  title: ''
  type: Packages
  url: packages/platform9-packages.yml
- group: design
  href: https://artifacts.apis.io/platform9/conventions/platform9-conventions.yml
  title: ''
  type: Conventions
  url: conventions/platform9-conventions.yml
- group: design
  href: https://artifacts.apis.io/platform9/conformance/platform9-conformance.yml
  title: ''
  type: Conformance
  url: conformance/platform9-conformance.yml
- group: auth
  href: https://artifacts.apis.io/platform9/conformance/platform9-conformance.yml
  title: ''
  type: Compliance
  url: conformance/platform9-conformance.yml
- group: design
  href: https://artifacts.apis.io/platform9/lifecycle/platform9-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/platform9-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/platform9/changelog/platform9-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/platform9-changelog.yml
- group: auth
  href: https://artifacts.apis.io/platform9/security/platform9-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/platform9-domain-security.yml
- group: other
  href: https://artifacts.apis.io/platform9/privacy/platform9-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/platform9-privacy-policy.yml
created: '2026-07-17'
description: Platform9 is an enterprise private cloud company whose flagship Private Cloud Director is a full-featured VMware alternative for running virtual machines and containers on your own hardware. Built on a hardened OpenStack and Kubernetes foundation, it delivers high availability, live migration, dynamic resource rebalancing, and multi-tenancy, and exposes an OpenStack-compatible REST API (Keystone identity, Nova compute, Cinder block storage, Neutron networking, Glance images, and a Kubernetes service) together with the unified pcdctl CLI so teams can automate compute, storage, networking, and cluster operations programmatically at scale. Platform9 also offers Managed OpenStack, Managed Kubernetes, a free Community Edition, and the vJailbreak VMware migration tool.
image: https://logo.clearbit.com/platform9.com
layout: provider
modified: '2026-10-06'
name: Platform9
nav: Providers
network: true
overview: 'Platform9 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Private Cloud, OpenStack, and Kubernetes.


  Platform9''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 18 more developer resources.'
random_paper: 6
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 35.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.63
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 36.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/platform9/platform9-2026-09-02T151434.png
security:
- kind: authentication
  name: Platform9 Authentication
  slug: platform9-authentication
  summary_line: token/http · 5 schemes
- kind: domain-security
  name: Platform9 Domain Security
  slug: platform9-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: platform9
tags:
- Company
- Infrastructure
- Private Cloud
- OpenStack
- Kubernetes
- Virtualization
- Infrastructure-as-a-Service
- VMware Migration
- Cloud Management
website: http://platform9.com/
---
