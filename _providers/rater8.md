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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rater8/llms/rater8-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rater8-llms.txt
- group: agent
  href: https://artifacts.apis.io/rater8/well-known/rater8-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rater8-well-known.yml
- group: other
  href: https://artifacts.apis.io/rater8/hosts/rater8-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rater8-hosts.yml
- group: other
  href: https://artifacts.apis.io/rater8/vendors/rater8-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rater8-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rater8/security/rater8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rater8-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rater8.com/
coverage:
  checked: '2026-11-15'
  detail: The provider's website returns HTML with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://rater8.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Rater8 provides a healthcare reputation management platform that helps healthcare organizations collect, analyze, and act on patient feedback. The solution offers AI‑driven sentiment analysis, review dashboards, reputation scorecards, and tools for managing online reviews across multiple sites. By automating feedback collection and delivering actionable insights, Rater8 enables providers to improve their online presence, attract more patients, and enhance staff recruitment.
image: https://rater8.com/wp-content/uploads/2026/03/rater8-Persona-Webpage-Illustration-Practice-Admin_Vert-e1768279440133.png
layout: provider
modified: '2026-11-15'
name: Rater8
nav: Providers
network: true
overview: Rater8 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Reputation, Management, Software-as-a-Service, and Platform.
plans:
- name: Rater8 Plans Pricing
  plan_count: 0
  slug: rater8-plans-pricing
random_paper: 38
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 12.1
      score: 7.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.81
  coverage:
    artifact_dirs: 9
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rater8 Domain Security
  slug: rater8-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: rater8
tags:
- Healthcare
- Reputation
- Management
- Software-as-a-Service
- Platform
website: https://rater8.com/
---
