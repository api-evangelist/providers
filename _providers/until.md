---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/until/security/until-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/until-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://www.untillabs.com/science-technology
- group: company
  title: ''
  type: Website
  url: https://www.untillabs.com/
- group: company
  title: ''
  type: Blog
  url: https://www.untillabs.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.untillabs.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/until-labs
- group: operate
  title: ''
  type: Roadmap
  url: https://www.untillabs.com/roadmap
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/untillabs
- group: company
  title: ''
  type: Twitter
  url: https://x.com/untillabs
- group: company
  title: ''
  type: Careers
  url: https://www.untillabs.com/careers
- group: operate
  title: ''
  type: FAQ
  url: https://www.untillabs.com/faq
created: '2026-07-17'
description: Until (Until Labs) is a biotechnology company building the medical infrastructure to pause biological time. It is developing reversible cryopreservation systems for human organs, starting with organ-scale reversible cryopreservation to solve the donor-organ procurement and matching problem, and methodically scaling toward whole-body preservation. The lab translates the fundamentals of cryobiology into engineered workflows across five dimensions — perfusion, cryoprotectants, cooling, rewarming, and organ health assessment — using vitrification (glass, not ice) to prevent ice formation during preservation and safe rewarming. Founded by Laura Deming and Hunter Davis, Until has raised $100M+ to date and is backed by Founders Fund. Until is a research-and-development company with no public API surface; this profile captures its identity and public web properties for the API Evangelist network.
image: https://raw.githubusercontent.com/api-evangelist/until/refs/heads/main/until-logo.png
layout: provider
modified: '2026-07-21'
name: Until
nav: Providers
network: true
overview: 'Until is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Health, Cryopreservation, and Cryobiology.


  Until''s developer surface includes engineering blog, support, FAQ, and 8 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.05
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/until/until-2026-10-11T194157.png
security:
- kind: domain-security
  name: Until Domain Security
  slug: until-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: until
tags:
- Company
- Biotechnology
- Health
- Cryopreservation
- Cryobiology
- Organ Preservation
- Medical Infrastructure
- Research
website: https://www.untillabs.com/
---
