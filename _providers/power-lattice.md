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
  href: https://artifacts.apis.io/power-lattice/security/power-lattice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/power-lattice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://powerlatticeinc.com/
- group: company
  title: ''
  type: About
  url: https://powerlatticeinc.com/about
- group: company
  title: ''
  type: News
  url: https://powerlatticeinc.com/news
created: '2026-07-17'
description: Power Lattice (Powerlattice) is a semiconductor and power-management startup building power delivery solutions for AI accelerators and GPUs. Its core product is an industry-first power delivery chiplet that integrates voltage regulation directly into the processor package, addressing the data-center "power wall" as AI chips push past 2,000 watts. The Rainier micro-IVR architecture combines miniaturized on-die magnetic inductors, advanced control-circuit innovations, a vertical design, and a programmable software layer to deliver 50%+ power reduction, 2-3X performance-per-watt gains, and extended system lifetime. Backed by Playground Global, the company raised $25M to break the AI power wall. This is a hardware company with no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/power-lattice.png
layout: provider
modified: '2026-07-20'
name: Power Lattice
nav: Providers
network: true
overview: 'Power Lattice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compute, Semiconductors, Power Management, and AI Infrastructure.


  Power Lattice''s developer surface includes product news and 3 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.44
  coverage:
    artifact_dirs: 3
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
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/power-lattice/power-lattice-2026-09-02T151838.png
security:
- kind: domain-security
  name: Power Lattice Domain Security
  slug: power-lattice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: power-lattice
tags:
- Company
- Compute
- Semiconductors
- Power Management
- AI Infrastructure
- Hardware
- Data Center
website: https://powerlatticeinc.com/
---
