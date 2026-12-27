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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/scuba/security/scuba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scuba-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://behavure.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.behavure.ai
- group: company
  title: ''
  type: Blog
  url: https://behavure.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/behavure
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://behavure.ai/privacy
- group: operate
  title: Scuba Release Notes
  type: ChangeLog
  url: https://docs.scuba.io/release-notes/
- group: design
  href: https://artifacts.apis.io/scuba/lifecycle/scuba-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scuba-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/scuba/llms/scuba-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scuba-llms.txt
created: '2026-07-17'
description: Scuba (Scuba Analytics, formerly Interana) is a real-time behavioral and customer analytics platform for self-service exploration of large-scale event data, backed by Battery Ventures and DCVC. The company is rebranding to Behavure AI and extending its behavioral query engine to detect drift, explain decisions, and govern AI agents across models, systems, and users. Scuba publishes product user guides, admin guides, a glossary, dated release notes, and a Tableau connector at docs.scuba.io (now docs.behavure.ai), but does not currently expose a public developer REST API reference, SDKs, or machine-readable API specification.
image: https://behavure.ai/images/illustrations/behavure-logo.svg
layout: provider
modified: '2026-07-21'
name: Scuba
nav: Providers
network: true
overview: 'Scuba is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Behavioral Analytics, Customer Analytics, and Event Data.


  Scuba''s developer surface includes documentation, engineering blog, changelog, and 6 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.7
      facet: regulatory
      mean: 15.1
      score: 3.8
      weight: 0.15
    base: 10.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.5
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scuba/scuba-2026-09-02T154620.png
security:
- kind: domain-security
  name: Scuba Domain Security
  slug: scuba-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scuba
tags:
- Company
- Analytics
- Behavioral Analytics
- Customer Analytics
- Event Data
- Product Analytics
- Artificial Intelligence
- Agent Governance
- Observability
- Data
website: https://behavure.ai
---
