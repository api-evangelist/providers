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
- group: other
  href: https://artifacts.apis.io/quantware/hosts/quantware-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quantware-hosts.yml
- group: other
  href: https://artifacts.apis.io/quantware/vendors/quantware-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quantware-vendors.yml
- group: auth
  href: https://artifacts.apis.io/quantware/security/quantware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quantware.com
- group: docs
  title: ''
  type: Documentation
  url: https://quantware.com/technology
- group: docs
  title: ''
  type: APIReference
  url: https://quantware.com/technology
- group: start
  title: ''
  type: GettingStarted
  url: https://quantware.com/forms/download-whitepaper
- group: operate
  title: ''
  type: Support
  url: https://quantware.com/contact
- group: company
  title: ''
  type: Blog
  url: https://quantware.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quantware.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quantware.com/privacy-policy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://quantware.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Quantware is an industrial quantum processor company founded in 2021 as a spin‑out from QuTech at TU Delft. It designs, fabricates and integrates superconducting quantum processors using its VIO™ architecture, aiming to deliver utility‑scale quantum computing hardware to the ecosystem. Headquartered in Delft, the Netherlands, Quantware serves customers worldwide, offering processors, peripherals, foundry and packaging services, and operates under the Quantum Open Architecture model.
image: https://cdn.prod.website-files.com/68ef71c634061d6e61fc1629/691f308915f296dcee02d5ca_93e3bda86dd79efd9b81dc04e961b685_qw-open_graph-1200x630.png
layout: provider
modified: '2026-12-20'
name: Quantware
nav: Providers
network: true
overview: 'Quantware is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Quantum Processors, Peripherals, Foundry Services, Packaging Services, and Quantum Computing.


  Quantware''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 6 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quantware Domain Security
  slug: quantware-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: quantware
tags:
- Quantum Processors
- Peripherals
- Foundry Services
- Packaging Services
- Quantum Computing
website: https://quantware.com
---
