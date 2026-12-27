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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JoinLayer API provides endpoints for pipelines, field mapping, enrichment and operational data synchronization.
  name: JoinLayer API
  slug: api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/joinlayer-app/plans/joinlayer-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/joinlayer-app-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/joinlayer-app/well-known/joinlayer-app-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/joinlayer-app-app-security.txt
- group: agent
  href: https://artifacts.apis.io/joinlayer-app/well-known/joinlayer-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/joinlayer-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/joinlayer-app/hosts/joinlayer-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joinlayer-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/joinlayer-app/vendors/joinlayer-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joinlayer-app-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/joinlayer
- group: auth
  href: https://artifacts.apis.io/joinlayer-app/security/joinlayer-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joinlayer-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinlayer.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.joinlayer.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://joinlayer.app/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.joinlayer.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.joinlayer.app/privacy
- group: operate
  title: ''
  type: Support
  url: https://joinlayer.app/security/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/joinlayer/agent-toolkit
coverage:
  checked: '2026-11-13'
  detail: Docs are served as a JavaScript single-page app with no machine‑readable OpenAPI spec available.
  evidence:
  - status: 200
    url: https://docs.joinlayer.app/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: JoinLayer provides a platform that sits between operational databases and analytics targets, enabling teams to map fields, join lookup context, preview exact output, validate target contracts, and run real‑time, backfill, or scheduled synchronizations. It supports PostgreSQL, MySQL, BigQuery, Kafka, ClickHouse and more, offering enrichment, validation, and diagnostics to ensure analytics‑ready rows before they land.
layout: provider
modified: '2026-11-13'
name: JoinLayer
nav: Providers
network: true
overview: 'JoinLayer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Integration, Data Enrichment, Real-time Sync, Data Validation, and Operational Analytics.


  JoinLayer''s developer surface includes documentation, pricing, support, and 11 more developer resources.'
plans:
- name: JoinLayer Plans Pricing
  plan_count: 6
  slug: joinlayer-app-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 17.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.16
  coverage:
    artifact_dirs: 9
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.9
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 17.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joinlayer-app/joinlayer-app-2026-12-08T221943.png
security:
- kind: domain-security
  name: JoinLayer Domain Security
  slug: joinlayer-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: joinlayer-app
tags:
- Data Integration
- Data Enrichment
- Real-time Sync
- Data Validation
- Operational Analytics
- Database Sync
- Kafka Integration
website: https://joinlayer.app/
---
