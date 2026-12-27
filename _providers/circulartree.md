---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/circulartree/hosts/circulartree-hosts.yml
  title: ''
  type: Hosts
  url: hosts/circulartree-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://circulartree.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://circulartree.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://circulartree.com/legal-notice
- group: operate
  title: ''
  type: Support
  url: https://circulartree.com/contact
coverage:
  checked: '2026-11-29'
  detail: Main website renders pages via JavaScript, no machine‑readable OpenAPI spec found.
  evidence:
  - status: 404
    url: https://circulartree.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: CircularTree provides PCF (Product Carbon Footprint) and Company Certificate Management software to help manufacturers and enterprises achieve sustainability compliance. Their platform offers tools like CarbonBlock, PACIFIC, CarbonMatch, and CSRDresponder to calculate, manage, and exchange product carbon footprints and certificates, integrating with standards such as Catena‑X. The solution aims to streamline workflows, reduce environmental impact, and support regulatory reporting for global supply chains.
layout: provider
modified: '2026-11-29'
name: CircularTree
nav: Providers
network: true
overview: 'CircularTree is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sustainability, Carbon Footprint, Certificate Management, Enterprise Software, and Environmental Compliance.


  CircularTree''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 8.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/circulartree/circulartree-2026-12-08T200100.png
slug: circulartree
tags:
- Sustainability
- Carbon Footprint
- Certificate Management
- Enterprise Software
- Environmental Compliance
---
