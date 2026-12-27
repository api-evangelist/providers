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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/peak-energy/llms/peak-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peak-energy-llms.txt
- group: other
  href: https://artifacts.apis.io/peak-energy/hosts/peak-energy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peak-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/peak-energy/vendors/peak-energy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/peak-energy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/peak-energy/security/peak-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peak-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peakenergy.com
- group: company
  title: ''
  type: About
  url: https://peakenergy.com/company/about
- group: company
  title: ''
  type: Newsroom
  url: https://peakenergy.com/news/latest
- group: company
  title: ''
  type: Careers
  url: https://peakenergy.com/get-in-touch/careers
- group: other
  title: ''
  type: CookiePolicy
  url: https://peakenergy.com/legal/cookie-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/peakenergytech/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@PeakEnergyUSA
- group: other
  title: ''
  type: X
  url: https://x.com/peakenergytech
coverage:
  checked: '2026-12-23'
  detail: peakenergy.com is a Framer marketing site for its Peak Grid Storage sodium-ion battery hardware; its navigation and product page link no developer docs or API, and the only integration it mentions is 'Standard EMS integration points' for site installation.
  evidence:
  - status: 200
    url: https://peakenergy.com
  - status: 200
    url: https://peakenergy.com/product/grid-storage-1
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Peak Energy is a US energy storage company that designs, manufactures and deploys grid-scale sodium-ion battery storage systems for AI data centers, utilities and independent power producers. Its Peak Grid Storage product is a fully passive system that runs without active cooling or augmentation, with grid operations in Watkins, Colorado since August 2025. It has ESS engineering in Burlingame, California and cell R&D in Broomfield, Colorado. No public developer API or documentation was found on its website.
image: https://framerusercontent.com/assets/dwMrtCbQLWZBWhIRGwkAPMcHLd8.jpg
layout: provider
modified: '2026-12-23'
name: Peak Energy
nav: Providers
network: true
overview: 'Peak Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy Storage, Sodium-Ion Batteries, Grid Storage, and Clean Energy.


  Peak Energy''s developer surface includes YouTube channel and 11 more developer resources.'
plans:
- name: Peak Energy Plans Pricing
  plan_count: 0
  slug: peak-energy-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Peak Energy Rate Limits
  slug: peak-energy-rate-limits
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.15
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.6
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.6
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: Peak Energy Domain Security
  slug: peak-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: peak-energy
tags:
- Company
- Energy Storage
- Sodium-Ion Batteries
- Grid Storage
- Clean Energy
- Manufacturing
website: https://peakenergy.com
---
