---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://andustry.com'', ''status'': 308, ''note'': ''declared website redirects to https://standardgaussian.com/ — a different registrable domain (andustry.com -> standardgaussian.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
artifact_total: 3
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://andustry.com/
- group: commercial
  href: https://artifacts.apis.io/andustry/plans/andustry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/andustry-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/andustry/security/andustry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/andustry-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://andustry.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/andustry/security/andustry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andustry-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/andustry/well-known/andustry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/andustry-well-known.yml
- group: auth
  href: https://artifacts.apis.io/andustry/well-known/andustry-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/andustry-security.txt
- group: company
  title: ''
  type: Website
  url: https://andustry.com
- group: company
  title: ''
  type: About
  url: https://andustry.com/about
- group: operate
  title: ''
  type: Support
  url: mailto:sourcing@andustry.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/andustry-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/andustry_hq
- group: company
  title: ''
  type: Crunchbase
  url: https://www.ycombinator.com/companies/andustry
created: '2026-07-17'
description: Andustry is an AI-native industrial equipment broker that streamlines sourcing and procurement for manufacturers. The platform combines AI-powered supplier discovery with manual qualification and commercial negotiation to source industrial machines (CNC mills, lathes, press brakes, laser cutters, robotic cells), machined/forged/cast parts, and robotics and electronics across Europe, China, India, and the United States. Clients hand off a sourcing need and Andustry returns a verified supplier shortlist within 24-48 hours, delivering an average of roughly 30% cost savings and 2x faster sourcing timelines on a commission-only basis with no subscription. Founded in 2026 (Y Combinator Spring 2026 batch) by Het Dave and Johann Stuerken and operated as Andustry GmbH.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/andustry.png
layout: provider
modified: '2026-07-17'
name: Andustry
nav: Providers
network: true
overview: 'Andustry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial, Manufacturing, Procurement, and Sourcing.


  Andustry''s developer surface includes pricing, support, and 11 more developer resources.'
plans:
- name: Andustry Plans Pricing
  plan_count: 0
  slug: andustry-plans-pricing
random_paper: 10
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 7.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.85
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/andustry/andustry-2026-07-25T200231.png
security:
- kind: domain-security
  name: Andustry Domain Security
  slug: andustry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Andustry Vulnerability Disclosure
  slug: andustry-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: andustry
tags:
- Company
- Industrial
- Manufacturing
- Procurement
- Sourcing
- Supply Chain
- Robotics
- Artificial Intelligence
- Y Combinator
website: https://andustry.com
---
