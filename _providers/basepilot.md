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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/basepilot/hosts/basepilot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/basepilot-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.basepilot.com/legal-pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.basepilot.com/legal-pages/privacy-policy
- group: auth
  href: https://artifacts.apis.io/basepilot/security/basepilot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/basepilot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.basepilot.com/
coverage:
  checked: '2026-12-10'
  detail: OpenAPI endpoint returned an HTML shell instead of a machine‑readable spec, indicating docs are rendered via JavaScript.
  evidence:
  - status: 200
    url: https://app.basepilot.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Basepilot provides an AI‑driven platform that helps businesses automate their flight‑planning and logistics operations. Leveraging advanced machine‑learning models, the service offers route optimization, real‑time tracking, and predictive maintenance insights for fleets of drones and autonomous vehicles. The company, backed by Y‑Combinator, focuses on reducing operational costs and improving safety through data‑centric decision making across various industries such as delivery, agriculture, and infrastructure inspection.
image: https://framerusercontent.com/images/IWv8jUsjK8Tbyjr4sOpkWSph4VQ.png
layout: provider
modified: '2026-12-10'
name: Basepilot
nav: Providers
network: true
overview: Basepilot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Logistics, Automation, and Drone.
random_paper: 3
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.61
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Basepilot Domain Security
  slug: basepilot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: basepilot
tags:
- Company
- Artificial Intelligence
- Logistics
- Automation
- Drone
website: https://www.basepilot.com/
---
