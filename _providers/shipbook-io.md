---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Use the Shipbook Server API to work with logs and app data.
  name: Shipbook Server API
  slug: shipbook-server-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/shipbook-io/plans/shipbook-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shipbook-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shipbook-io/changelog/shipbook-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shipbook-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/shipbook-io/authentication/shipbook-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipbook-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/shipbook-io/conformance/shipbook-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipbook-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shipbook-io/llms/shipbook-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipbook-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/shipbook-io/well-known/shipbook-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shipbook-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/shipbook-io/well-known/shipbook-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipbook-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/shipbook-io/hosts/shipbook-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shipbook-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/shipbook-io/vendors/shipbook-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shipbook-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/shipbook-io/packages/shipbook-io-packages.yml
  title: ''
  type: SDKs
  url: packages/shipbook-io-packages.yml
- group: build
  href: https://artifacts.apis.io/shipbook-io/packages/shipbook-io-packages.yml
  title: ''
  type: Packages
  url: packages/shipbook-io-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shipbook.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.shipbook.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.shipbook.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.shipbook.io/docs/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shipbook.io/
- group: auth
  href: https://artifacts.apis.io/shipbook-io/security/shipbook-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipbook-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shipbook.io/
created: '2026-11-24'
description: Shipbook provides an AI‑powered mobile and web application logging platform. It helps developers collect, search, and analyze logs from iOS, Android, React Native, Flutter, Browser, Node.js and Python apps. The service offers smart cloud log search, AI‑driven error fixing, and integrations with GitHub, Firebase Crashlytics, Jira and Slack. Over 15 million devices send billions of logs each month, enabling real‑time monitoring, alerting, and issue triage for startups and enterprises.
image: https://www.shipbook.io/images/og/shipbook-og.png
layout: provider
modified: '2026-11-24'
name: Shipbook
nav: Providers
network: true
overview: 'Shipbook is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logging, Mobile, Artificial Intelligence, and Developer Tools.


  Shipbook''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: Shipbook Plans Pricing
  plan_count: 5
  slug: shipbook-io-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 27.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.2
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Shipbook Authentication
  slug: shipbook-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Shipbook Domain Security
  slug: shipbook-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shipbook-io
tags:
- Company
- Logging
- Mobile
- Artificial Intelligence
- Developer Tools
website: https://shipbook.io/
---
