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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/synapse-semiconductor/hosts/synapse-semiconductor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/synapse-semiconductor-hosts.yml
- group: other
  href: https://artifacts.apis.io/synapse-semiconductor/vendors/synapse-semiconductor-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/synapse-semiconductor-vendors.yml
- group: auth
  href: https://artifacts.apis.io/synapse-semiconductor/security/synapse-semiconductor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synapse-semiconductor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://synapsesemi.org
- group: company
  title: ''
  type: Careers
  url: https://www.synapsesemi.org/careers
coverage:
  checked: '2026-12-24'
  detail: Synapse Semiconductor's site is a two-page brochure (home and careers) for a pre-product robotics vision-chip startup with no docs, API, SDK, GitHub org or package; the only other host it links, os.synapsesemi.org, is a noindex magic-link login to its internal operating system.
  evidence:
  - status: 200
    url: https://www.synapsesemi.org/
  - status: 200
    url: https://www.synapsesemi.org/careers
  - status: 404
    url: https://www.synapsesemi.org/docs
  - status: 404
    url: https://www.synapsesemi.org/llms.txt
  - status: 200
    url: https://os.synapsesemi.org/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Synapse Semiconductor (YC S26) is a US semiconductor lab building digital chips for humanoid robots that run diffusion models. Its vision chip filters what a camera sees on-device and passes only relevant information to downstream compute, and the company develops novel devices, transistors, sensors and memory systems in house through to product. It publishes no public API, SDK or developer program.
image: https://www.synapsesemi.org/apple-touch-icon.png
layout: provider
modified: '2026-12-24'
name: Synapse Semiconductor
nav: Providers
network: true
overview: Synapse Semiconductor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Semiconductors, Sensors, Compute, Memory Systems, and Transistors.
plans:
- name: Synapse Semiconductor Plans Pricing
  plan_count: 0
  slug: synapse-semiconductor-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Synapse Semiconductor Rate Limits
  slug: synapse-semiconductor-rate-limits
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Synapse Semiconductor Domain Security
  slug: synapse-semiconductor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: synapse-semiconductor
tags:
- Semiconductors
- Sensors
- Compute
- Memory Systems
- Transistors
- Robotics
- Computer Vision
- Hardware
website: https://synapsesemi.org
---
