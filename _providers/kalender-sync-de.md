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
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Publish events as hosted calendar feeds and keep subscribers in sync.
  name: Kalender Sync API
  slug: sync
- baseURL: https://api.kalender-sync.de
  baseurl_source: declared
  description: Publish events as hosted calendar feeds and keep subscribers in sync.
  name: Kalender Sync API V1 API
  slug: kalender-sync-api-v1-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/kalender-sync-de/plans/kalender-sync-de-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kalender-sync-de-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kalender-sync-de/rules/kalender-sync-de-rules.yml
  title: ''
  type: Spectral
  url: rules/kalender-sync-de-rules.yml
- group: design
  href: https://artifacts.apis.io/kalender-sync-de/vocabulary/kalender-sync-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kalender-sync-de-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kalender-sync-de/conformance/kalender-sync-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kalender-sync-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kalender-sync-de/llms/kalender-sync-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kalender-sync-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/kalender-sync-de/well-known/kalender-sync-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kalender-sync-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/kalender-sync-de/hosts/kalender-sync-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kalender-sync-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/kalender-sync-de/vendors/kalender-sync-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kalender-sync-de-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://kalender-sync.de/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://kalender-sync.de/en/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.kalender-sync.de/login
- group: company
  title: ''
  type: Blog
  url: https://kalender-sync.de/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kalender-sync.de/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kalender-sync.de/getting-started/what-is-kalender-sync/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kalender-sync
- group: auth
  href: https://artifacts.apis.io/kalender-sync-de/security/kalender-sync-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kalender-sync-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kalender-sync.de/
created: '2026-11-13'
description: Kalender Sync provides a GDPR‑compliant calendar synchronization service based in Germany. It connects Outlook, Google, Apple iCloud, GMX, WEB.DE, mailbox.org and other providers, offering bi‑directional sync, sharing, and AI‑assistant integration. Plans start at €5 per month with a 7‑day free trial.
image: https://kalender-sync.de/images/og/default.png
layout: provider
modified: '2026-11-13'
name: Kalender Sync
nav: Providers
network: true
overview: 'Kalender Sync publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API V1 API, and 1 more. Tagged areas include Company.


  The Kalender Sync catalog on APIs.io includes 1 Spectral governance ruleset.


  Kalender Sync''s developer surface includes pricing, engineering blog, documentation, API reference, and 13 more developer resources.'
plans:
- name: Kalender Sync Plans Pricing
  plan_count: 3
  slug: kalender-sync-de-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Kalender Sync API Rules
  rule_count: 37
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 4
  slug: kalender-sync-de-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 33.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.53
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 42.7
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/kalender-sync-de/kalender-sync-de-2026-12-08T222344.png
security:
- kind: domain-security
  name: Kalender Sync Domain Security
  slug: kalender-sync-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kalender-sync-de
tags:
- Company
website: https://kalender-sync.de/
---
