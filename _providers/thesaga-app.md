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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Help documentation for the SAGA CRM platform.
  name: SAGA Help Center
  slug: saga-help-center
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/thesaga-app/plans/thesaga-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thesaga-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thesaga-app/changelog/thesaga-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thesaga-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/thesaga-app/conformance/thesaga-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thesaga-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thesaga-app/llms/thesaga-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thesaga-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/thesaga-app/well-known/thesaga-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thesaga-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/thesaga-app/hosts/thesaga-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thesaga-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/thesaga-app/vendors/thesaga-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thesaga-app-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.thesaga.app/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.thesaga.app/articles/5358325-onboarding-your-fast-track-to-network-marketing
- group: auth
  href: https://artifacts.apis.io/thesaga-app/security/thesaga-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thesaga-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thesaga.app/
- group: docs
  title: ''
  type: Documentation
  url: https://thesaga.app/features
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thesaga.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thesaga.app/privacy
- group: operate
  title: ''
  type: Support
  url: https://help.thesaga.app/
coverage:
  checked: '2026-11-27'
  detail: Help documentation is rendered HTML with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://help.thesaga.app/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Workflow Associates LLC provides SAGA, a network‑marketing CRM designed to turn daily follow‑up into a structured plan. The platform offers pipeline management, guided actions, email broadcasts, shareable prospect pages, and team‑wide coordination tools. It aims to help network marketers maintain consistent engagement, automate lead nurturing, and scale their businesses through integrated CRM and marketing features.
image: https://www.thesaga.app/og-image.jpg
layout: provider
modified: '2026-11-26'
name: Workflow Associates LLC
nav: Providers
network: true
overview: 'Workflow Associates LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Network Marketing, CRM, and Email Broadcast.


  Workflow Associates LLC''s developer surface includes changelog, getting-started guide, documentation, support, and 11 more developer resources.'
plans:
- name: Workflow Associates LLC Plans Pricing
  plan_count: 2
  slug: thesaga-app-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 21.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.37
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 22.4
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Workflow Associates LLC Domain Security
  slug: thesaga-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thesaga-app
tags:
- Network Marketing
- CRM
- Email Broadcast
website: https://thesaga.app/
---
