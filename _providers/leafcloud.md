---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 1
apis:
- description: Leafcloud exposes its infrastructure through the standard OpenStack APIs, used via the OpenStack CLI with an RC file downloaded from the dashboard. Leafcloud does not publish its own API contract or s
  name: Leafcloud OpenStack API
  slug: openstack
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/leafcloud/plans/leafcloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leafcloud-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/leafcloud/cli/leafcloud-cli.yml
  title: ''
  type: CLI
  url: cli/leafcloud-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://leaf.cloud/security
- group: agent
  href: https://artifacts.apis.io/leafcloud/llms/leafcloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leafcloud-llms.txt
- group: other
  href: https://artifacts.apis.io/leafcloud/hosts/leafcloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leafcloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/leafcloud/vendors/leafcloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leafcloud-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://leaf.cloud/security/
- group: auth
  href: https://artifacts.apis.io/leafcloud/security/leafcloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/leafcloud-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/leafcloud/security/leafcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leafcloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leaf.cloud/
- group: company
  title: ''
  type: Blog
  url: https://leaf.cloud/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leaf.cloud/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.leaf.cloud/en/latest/Getting-Started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leafcloudhq
- group: start
  title: ''
  type: Login
  url: https://my.leaf.cloud
- group: commercial
  title: ''
  type: Pricing
  url: https://leaf.cloud/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leaf.cloud/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://leaf.cloud/signup/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.leaf.cloud/
- group: operate
  title: ''
  type: Support
  url: https://support.leaf.cloud/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leaf.cloud/terms/
coverage:
  checked: '2026-11-24'
  detail: Leafcloud documents only OpenStack CLI usage; no OpenAPI or endpoint catalog is published and identity.leaf.cloud answers 403 to anonymous GETs.
  evidence:
  - status: 200
    url: https://docs.leaf.cloud/en/latest/Getting-Started/Using-Openstack-CLI/
  - status: 403
    url: https://identity.leaf.cloud/v3
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Leafcloud is a Dutch sovereign cloud infrastructure provider operating heat-reuse mini data centers (Leaf sites) in the Amsterdam area, where server heat warms water for host buildings. Its OpenStack- and Kubernetes-based platform offers virtual machines, NVIDIA GPU compute (A30, A100, H100, RTX PRO 6000 Blackwell), managed Kubernetes and databases, programmable through the standard OpenStack APIs and CLI.
image: https://leaf.cloud/illustrations/carbon-reducing.avif
layout: provider
modified: '2026-11-24'
name: Leafcloud
nav: Providers
network: true
overview: 'Leafcloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Infrastructure, OpenStack, Kubernetes, and GPU.


  Leafcloud''s developer surface includes CLI, engineering blog, documentation, getting-started guide, pricing, signup flow, support, and 14 more developer resources.'
plans:
- name: Leafcloud Plans Pricing
  plan_count: 5
  slug: leafcloud-plans-pricing
random_paper: 23
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 32.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leafcloud/leafcloud-2026-12-08T224153.png
security:
- kind: domain-security
  name: Leafcloud Domain Security
  slug: leafcloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Leafcloud Trust Center
  slug: leafcloud-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: leafcloud
tags:
- Cloud
- Infrastructure
- OpenStack
- Kubernetes
- GPU
- Sovereign Cloud
- Sustainability
website: https://leaf.cloud/
---
