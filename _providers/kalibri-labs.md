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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer documentation for Kalibri Labs' hospitality data and forecasting APIs.
  name: Kalibri Labs API
  slug: kalibri-labs-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kalibri-labs/llms/kalibri-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kalibri-labs-llms.txt
- group: design
  href: https://artifacts.apis.io/kalibri-labs/conformance/kalibri-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kalibri-labs-conformance.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kalibrilabs.com/terms-conditions/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KalibriLabs
- group: agent
  href: https://artifacts.apis.io/kalibri-labs/well-known/kalibri-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kalibri-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/kalibri-labs/hosts/kalibri-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kalibri-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/kalibri-labs/vendors/kalibri-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kalibri-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kalibri-labs/security/kalibri-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kalibri-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kalibrilabs.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.kalibrilabs.com/for-developers/
- group: docs
  title: ''
  type: APIReference
  url: https://www.kalibrilabs.com/for-developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kalibrilabs.com/for-developers/
- group: operate
  title: ''
  type: Support
  url: https://www.kalibrilabs.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.kalibrilabs.com/news-insights/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kalibrilabs.com/privacy-policy/
coverage:
  checked: '2026-12-19'
  detail: Developer portal provides documentation but no machine‑readable OpenAPI, GraphQL SDL, or other contract was found.
  evidence:
  - status: 200
    url: https://www.kalibrilabs.com/for-developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Kalibri Labs provides hospitality data and forecasting solutions through its AI‑powered Hummingbird platform. The company offers a suite of tools for owners, management companies, developers, brands, and property teams to optimize revenue, market investments, and portfolio performance. Its services include profit‑first analytics, market insights, forecasting AI, and extensive U.S. hotel performance data, helping clients make data‑driven decisions across the hotel industry.
image: https://www.kalibrilabs.com/wp-content/uploads/Home-hero-img-1c.png
layout: provider
modified: '2026-12-04'
name: Kalibri Labs
nav: Providers
network: true
overview: 'Kalibri Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Data, Forecasting, and Artificial Intelligence.


  Kalibri Labs'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 19.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kalibri-labs/kalibri-labs-2026-12-08T222355.png
security:
- kind: domain-security
  name: Kalibri Labs Domain Security
  slug: kalibri-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kalibri-labs
tags:
- Company
- Hospitality
- Data
- Forecasting
- Artificial Intelligence
- Revenue Management
website: https://kalibrilabs.com
---
