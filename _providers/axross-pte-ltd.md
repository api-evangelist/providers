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
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/axross-pte-ltd/llms/axross-pte-ltd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axross-pte-ltd-llms.txt
- group: agent
  href: https://artifacts.apis.io/axross-pte-ltd/well-known/axross-pte-ltd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/axross-pte-ltd-well-known.yml
- group: other
  href: https://artifacts.apis.io/axross-pte-ltd/hosts/axross-pte-ltd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axross-pte-ltd-hosts.yml
- group: other
  href: https://artifacts.apis.io/axross-pte-ltd/vendors/axross-pte-ltd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/axross-pte-ltd-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.axross.co/privacy-policy
- group: auth
  href: https://artifacts.apis.io/axross-pte-ltd/security/axross-pte-ltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axross-pte-ltd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.axross.co/
coverage:
  checked: '2026-12-10'
  detail: No public API documentation or machine‑readable contract was found on the provider’s website.
  evidence:
  - status: 200
    url: https://www.axross.co/
  reason: no-developer-program
  state: none
created: '2026-12-10'
description: Axross Pte Ltd provides AI-driven automated HVAC system controls for industrial facilities, enabling smarter, greener, and more efficient operations. Their solutions help lower energy consumption, meet sustainability goals, and optimize HVAC performance through advanced analytics and IoT integration. The company focuses on sustainable energy management and smart industry transformation.
layout: provider
modified: '2026-12-10'
name: Axross Pte Ltd
nav: Providers
network: true
overview: Axross Pte Ltd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, HVAC, Artificial Intelligence, Sustainability, and Industrial.
random_paper: 15
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 5.4
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: Axross Pte Ltd Domain Security
  slug: axross-pte-ltd-domain-security
  summary_line: TLSv1.3 · HSTS
slug: axross-pte-ltd
tags:
- Company
- HVAC
- Artificial Intelligence
- Sustainability
- Industrial
website: https://www.axross.co/
---
