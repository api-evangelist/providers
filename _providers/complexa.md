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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/complexa/hosts/complexa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/complexa-hosts.yml
- group: auth
  href: https://artifacts.apis.io/complexa/security/complexa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complexa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://complexa.io/
coverage:
  checked: '2026-10-10'
  detail: No public developer program or API documentation was found for Complexa.
  evidence:
  - status: 200
    url: https://complexa.io/
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Complexa provides AI-powered solutions to empower businesses, offering a platform that leverages artificial intelligence to enhance operations, decision-making, and customer engagement. The company focuses on delivering scalable AI tools and services tailored for enterprise needs, aiming to drive efficiency and innovation across various industry sectors.
image: https://img1.wsimg.com/isteam/getty/2171946409
layout: provider
modified: '2026-10-09'
name: Complexa
nav: Providers
network: true
overview: Complexa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise, Platform, and Automation.
random_paper: 25
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.56
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/complexa/complexa-2026-11-03T125015.png
security:
- kind: domain-security
  name: Complexa Domain Security
  slug: complexa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: complexa
tags:
- Company
- Artificial Intelligence
- Enterprise
- Platform
- Automation
website: https://complexa.io/
---
