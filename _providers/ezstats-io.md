---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API Overview as documented on the ezStats developer portal.
  name: ezStats API
  slug: ezstats-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/ezstats-io/plans/ezstats-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ezstats-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ezstats-io/llms/ezstats-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ezstats-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ezstats-io/well-known/ezstats-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ezstats-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ezstats-io/hosts/ezstats-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ezstats-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ezstats-io/vendors/ezstats-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ezstats-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ezstats-io/packages/ezstats-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ezstats-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ezstats-io/packages/ezstats-io-packages.yml
  title: ''
  type: Packages
  url: packages/ezstats-io-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://go.ezstats.io/register
- group: auth
  href: https://artifacts.apis.io/ezstats-io/security/ezstats-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezstats-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ezstats.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ezstats.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://ezstats.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ezstats.io/docs?page=api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://ezstats.io/docs?page=quickstart
- group: operate
  title: ''
  type: Support
  url: https://ezstats.io/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ezstats.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ezstats.io/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://ezstats.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ezstats
- group: other
  href: https://artifacts.apis.io/ezstats-io/privacy/ezstats-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ezstats-io-privacy-policy.yml
coverage:
  checked: '2026-11-07'
  detail: Public documentation exists but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://ezstats.io/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: ezStats provides traffic, SEO, heatmaps, and company intelligence in one platform. It offers AI-driven analytics, monitoring, and reporting for websites, with free AI recommendation checks and paid plans for deeper insights. Users can install a WordPress plugin, connect their site, and view dashboards showing traffic sources, rankings, AI answers, and more. The service emphasizes privacy, easy setup, and scalable plans for agencies and enterprises.
image: https://ezstats.io/assets/ezstats-logo-DMzKFl0_.png
layout: provider
modified: '2026-11-07'
name: ezStats
nav: Providers
network: true
overview: 'ezStats is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, SEO, Artificial Intelligence, Traffic, and Heatmaps.


  ezStats'' developer surface includes signup flow, documentation, API reference, getting-started guide, support, pricing, and 14 more developer resources.'
plans:
- name: ezStats Plans Pricing
  plan_count: 5
  slug: ezstats-io-plans-pricing
random_paper: 3
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 30.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.86
  coverage:
    artifact_dirs: 22
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
  provenance:
    conformance: unknown
    mcp: derived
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
- kind: authentication
  name: ezStats Authentication
  slug: ezstats-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ezStats Domain Security
  slug: ezstats-io-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: ezstats-io
tags:
- Analytics
- SEO
- Artificial Intelligence
- Traffic
- Heatmaps
website: https://ezstats.io/
---
