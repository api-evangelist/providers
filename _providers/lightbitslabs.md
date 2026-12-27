---
access_model:
  confidence: medium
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
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Cloud Block Storage API providing programmatic access to Lightbits SDS and Inferra services.
  name: Lightbits Labs API
  slug: lightbits-labs-api
- description: ICM API provides service credentials and login endpoints for Lightbits Labs' ICM service.
  name: ICM API
  slug: icm-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/lightbitslabs/plans/lightbitslabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lightbitslabs-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/lightbitslabs/cli/lightbitslabs-cli.yml
  title: ''
  type: CLI
  url: cli/lightbitslabs-cli.yml
- group: operate
  href: https://artifacts.apis.io/lightbitslabs/changelog/lightbitslabs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lightbitslabs-changelog.yml
- group: auth
  href: https://artifacts.apis.io/lightbitslabs/authentication/lightbitslabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightbitslabs-authentication.yml
- group: design
  href: https://artifacts.apis.io/lightbitslabs/conformance/lightbitslabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightbitslabs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lightbitslabs/llms/lightbitslabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightbitslabs-llms.txt
- group: agent
  href: https://artifacts.apis.io/lightbitslabs/well-known/lightbitslabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lightbitslabs-well-known.yml
- group: other
  href: https://artifacts.apis.io/lightbitslabs/hosts/lightbitslabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lightbitslabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/lightbitslabs/vendors/lightbitslabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lightbitslabs-vendors.yml
- group: build
  href: https://artifacts.apis.io/lightbitslabs/packages/lightbitslabs-packages.yml
  title: ''
  type: SDKs
  url: packages/lightbitslabs-packages.yml
- group: build
  href: https://artifacts.apis.io/lightbitslabs/packages/lightbitslabs-packages.yml
  title: ''
  type: Packages
  url: packages/lightbitslabs-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lightbitslabs.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.lightbitslabs.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lightbitslabs.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lightbitslabs.com/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.lightbitslabs.com
- group: company
  title: ''
  type: Blog
  url: https://www.lightbitslabs.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.lightbitslabs.com/lightbits-plug-ins/prerequisites--k8s--quick--start
- group: docs
  title: ''
  type: Documentation
  url: https://dev.lightbitslabs.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LightBitsLabs
- group: auth
  href: https://artifacts.apis.io/lightbitslabs/security/lightbitslabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightbitslabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lightbitslabs.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.lightbitslabs.com/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://open.lightbits.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.lightbits.ai/
coverage:
  checked: '2026-12-06'
  detail: Developer portal provides HTML documentation but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract was found.
  evidence:
  - status: 200
    url: https://dev.lightbitslabs.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Lightbits Labs provides software-defined block storage solutions optimized for AI inference and high‑performance workloads. Their portfolio includes Lightbits SDS, a Ceph‑compatible storage platform, and Inferra, an intelligent KV‑cache engine that accelerates large language model serving. The company targets cloud providers, enterprises, and hyperscale data centers seeking scalable, low‑latency storage and AI‑inference acceleration. Lightbits Labs emphasizes open‑source integration, Kubernetes support, and multi‑cloud deployments, offering detailed documentation, pricing, and support resources.
layout: provider
modified: '2026-12-05'
name: Lightbits Labs
nav: Providers
network: true
overview: 'Lightbits Labs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, Artificial Intelligence, Kubernetes, and Open Source.


  Lightbits Labs'' developer surface includes CLI, changelog, authentication, support, pricing, engineering blog, getting-started guide, and 18 more developer resources.'
plans:
- name: Lightbits Labs Plans Pricing
  plan_count: 1
  slug: lightbitslabs-plans-pricing
random_paper: 28
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 31.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.14
  coverage:
    artifact_dirs: 20
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 60.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lightbitslabs/lightbitslabs-2026-12-08T224656.png
security:
- kind: authentication
  name: Lightbits Labs Authentication
  slug: lightbitslabs-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lightbits Labs Domain Security
  slug: lightbitslabs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lightbitslabs
tags:
- Company
- Storage
- Artificial Intelligence
- Kubernetes
- Open Source
website: https://www.lightbitslabs.com
---
