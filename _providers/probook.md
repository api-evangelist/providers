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
- description: API for Probook platform enabling integration with home services automation.
  name: Probook API
  slug: probook-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/probook/hosts/probook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/probook-hosts.yml
- group: other
  href: https://artifacts.apis.io/probook/vendors/probook-vendors.yml
  title: ''
  type: Vendors
  url: vendors/probook-vendors.yml
- group: auth
  href: https://artifacts.apis.io/probook/security/probook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/probook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.probook.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.probook.ai/platform
- group: docs
  title: ''
  type: Documentation
  url: https://www.probook.ai/letter
- group: start
  title: ''
  type: GettingStarted
  url: https://www.probook.ai/demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.probook.ai/privacy
- group: other
  href: https://artifacts.apis.io/probook/privacy/probook-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/probook-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: The provider's website offers no developer documentation or API reference.
  evidence:
  - status: 200
    url: https://www.probook.ai
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: Probook is an AI operating system for home services, enabling businesses to automate customer interactions, dispatch, and front‑office operations. The platform combines large language models with domain‑specific workflows to deliver a seamless experience for tradespeople and their customers. Founded by industry veterans, Probook focuses on real‑world deployment, on‑site configuration, and outcome‑based guarantees, positioning itself as a trusted partner for the home services market.
layout: provider
modified: '2026-10-29'
name: Probook
nav: Providers
network: true
overview: 'Probook is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Home Services, Automation, and Platform.


  Probook''s developer surface includes documentation, getting-started guide, and 7 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 13.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/probook/probook-2026-11-03T141514.png
security:
- kind: domain-security
  name: Probook Domain Security
  slug: probook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: probook
tags:
- Company
- Artificial Intelligence
- Home Services
- Automation
- Platform
- Trade
website: https://www.probook.ai
---
