---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.vastspace.com
  baseurl_source: spec
  description: 'Informational product surface for Haven-1, billed as the world''s first commercial space station - a standalone crewed station designed to host four crew with 45 cubic meters of habitable volume. This '
  name: Vast Haven-1 Station
  slug: haven-1-station
- baseURL: https://www.vastspace.com
  baseurl_source: spec
  description: Informational product surface for Haven-2, a larger multi-module station positioned as a successor to the International Space Station for continuous human presence in low-Earth orbit. Hardware/spacefl
  name: Vast Haven-2 Station
  slug: haven-2-station
- baseURL: https://www.vastspace.com
  baseurl_source: spec
  description: Informational surface for the Haven-1 Lab, an in-space microgravity research and manufacturing facility supporting up to ten payloads, each up to 30 kilograms and 100 watts of continuous power. Payloa
  name: Vast Haven-1 Lab
  slug: haven-1-lab
- baseURL: https://www.vastspace.com
  baseurl_source: spec
  description: Informational surface covering Vast's Request for Proposals (RFP) and payload-partner program for research on Haven-1 across life sciences, physical sciences, technology demonstrations, biotechnology,
  name: Vast Payload & Research Opportunities
  slug: payload-research-opportunities
artifact_total: 9
collections:
- collection_type: open
  name: Vast (Informational - No Public API)
  slug: open-vast-space
common:
- group: company
  title: ''
  type: Blog
  url: https://www.vastspace.com/updates
- group: auth
  href: https://artifacts.apis.io/vast-space/security/vast-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vast-space-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vast-space
- group: company
  title: ''
  type: Website
  url: https://www.vastspace.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.vastspace.com/haven-1
- group: commercial
  href: https://artifacts.apis.io/vast-space/plans/vast-space-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vast-space-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vast-space/rate-limits/vast-space-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vast-space-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vast-space/finops/vast-space-finops.yml
  title: ''
  type: FinOps
  url: finops/vast-space-finops.yml
created: '2026-06-20'
description: Vast is a commercial space company building next-generation crewed space stations, beginning with Haven-1 (the first commercial space station, targeting a 2026 launch on a SpaceX Falcon 9) and the larger Haven-2. Vast is an aerospace hardware and human-spaceflight company; as of this writing it does not publish a public developer API. The surfaces catalogued here are informational product, research, and partnership pages rather than programmable HTTP APIs.
finops:
- has_sources: true
  method: generated
  name: Vast Finops
  primary_unit: ''
  service_category: Space and Aerospace
  slug: vast-space-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vast-space.png
layout: provider
modified: '2026-10-06'
name: Vast
nav: Providers
network: true
overview: 'Vast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Haven-1 Station, Haven-2 Station, Haven-1 Lab, and 1 more. Tagged areas include Space, Aerospace, Space Station, Human Spaceflight, and Microgravity.


  Vast''s developer surface includes engineering blog, documentation, and 6 more developer resources.'
plans:
- name: Vast Plans Pricing
  plan_count: 1
  slug: vast-space-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Vast Rate Limits
  slug: vast-space-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 18.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.53
  coverage:
    artifact_dirs: 12
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/vast-space/vast-space-2026-06-20T200831.png
security:
- kind: domain-security
  name: Vast Domain Security
  slug: vast-space-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: vast-space
tags:
- Space
- Aerospace
- Space Station
- Human Spaceflight
- Microgravity
- Research
- Informational
website: https://www.vastspace.com/
---
