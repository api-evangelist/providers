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
- description: API documentation for Fonixia virtual receptionist service, as listed in the Guides section.
  name: Fonixia API
  slug: fonixia-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/fonixia-fr/llms/fonixia-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fonixia-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/fonixia-fr/well-known/fonixia-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fonixia-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/fonixia-fr/hosts/fonixia-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fonixia-fr-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://fonixia.fr/login
- group: docs
  title: ''
  type: Documentation
  url: https://fonixia.fr/guides
- group: auth
  href: https://artifacts.apis.io/fonixia-fr/security/fonixia-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fonixia-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fonixia.fr/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://fonixia.fr/mcp
  - status: 200
    url: https://fonixia.fr/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: Fonixia is an AI-powered virtual receptionist service that answers phone calls 24/7 for small and medium businesses, handling client inquiries and booking appointments directly into calendars. It serves sectors such as healthcare, beauty, real estate, and hospitality, offering voice agents that integrate with existing workflows and provide multilingual support. The platform includes analytics, integration options, and a web dashboard for managing interactions and settings.
image: https://fonixia.fr/assets/img/og-fonixia.jpg
layout: provider
modified: '2026-11-08'
name: Fonixia
nav: Providers
network: true
overview: 'Fonixia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Virtual Receptionist, Phone Automation, and Small Business.


  Fonixia''s developer surface includes documentation and 6 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 10.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fonixia-fr/fonixia-fr-2026-12-08T210341.png
security:
- kind: domain-security
  name: Fonixia Domain Security
  slug: fonixia-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fonixia-fr
tags:
- Company
- Artificial Intelligence
- Virtual Receptionist
- Phone Automation
- Small Business
website: https://fonixia.fr/
---
