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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ge.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ge.com/news/rss.xml
- group: auth
  href: https://artifacts.apis.io/general-electric/security/general-electric-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/general-electric-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/general-electric/security/general-electric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/general-electric-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ge
- group: company
  title: ''
  type: Website
  url: https://www.ge.com
- group: other
  title: ''
  type: GE Aerospace
  url: https://www.geaerospace.com
- group: other
  title: ''
  type: GE Vernova
  url: https://www.gevernova.com
description: 'General Electric Company has reorganized into separate publicly traded companies: GE Aerospace, focused on jet engines and aviation systems, and GE Vernova, focused on energy and power generation. GE HealthCare was spun off in 2023. No unified public developer API portal is currently published by GE Aerospace or GE Vernova.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/general-electric.png
layout: provider
modified: '2026-10-06'
name: General Electric
nav: Providers
network: true
overview: 'General Electric is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Aerospace, Aviation, Energy, Manufacturing, and Fortune 500.


  General Electric''s developer surface includes engineering blog and 7 more developer resources.'
press:
- date: ''
  title: GE Vernova launches new portfolio of Grid Automation solutions to enhance grid resilience
  url: https://www.ge.com/news/press-releases/ge-vernova-launches-new-portfolio-of-grid-automation-solutions-to-enhance-grid-resilience
- date: ''
  title: GE Vernova unveils new AI-based software to advance ...
  url: https://www.ge.com/news/press-releases/ge-vernova-unveils-new-ai-based-software-to-advance-industrial-sustainability-operations-goals
- date: ''
  title: GE Board of Directors Approves Spin-Off of GE Vernova; GE Vernova and GE Aerospace to Launch April 2, 2024
  url: https://www.ge.com/news/press-releases/ge-board-of-directors-approves-spin-off-of-ge-vernova-ge-vernova-and-ge-aerospace-to
- date: ''
  title: Opening of Australia&#039;s first dual-fuel gas and green hydrogen capable power plant in New South Wales
  url: https://www.ge.com/news/press-releases/opening-of-australia-first-dual-fuel-gas-and-green-hydrogen-capable-power-plant-in
- date: ''
  title: GE Vernova’s Nuclear Fuel business receives regulatory approval to manufacture higher enrichment fuel
  url: https://www.ge.com/news/press-releases/ge-vernova-nuclear-fuel-business-receives-regulatory-approval-to-manufacture-higher-enrichment-fuel
- date: ''
  title: Testing with Ellie
  url: https://www.ge.com/news/press-releases/testing-with-ellie
- date: ''
  title: Artificial Intelligence | GE News
  url: https://www.ge.com/news/taxonomy/term/315
- date: ''
  title: GE Vernova unveils new AI-based software to advance industrial sustainability and operations goals simultaneously
  url: https://www.ge.com/news/press-releases/ge-vernova-unveils-new-ai-based-software-to-advance-industrial-sustainability-operations-goals
random_paper: 22
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.43
      facet: regulatory
      mean: 13.2
      score: 10.3
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.08
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/general-electric/general-electric-2026-06-20T181726.png
security:
- kind: domain-security
  name: General Electric Domain Security
  slug: general-electric-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: General Electric Vulnerability Disclosure
  slug: general-electric-vulnerability-disclosure
  summary_line: no policy recorded
slug: general-electric
tags:
- Aerospace
- Aviation
- Energy
- Manufacturing
- Fortune 500
website: https://www.ge.com
---
