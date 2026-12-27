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
  href: https://artifacts.apis.io/apostrophe/well-known/apostrophe-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apostrophe-www-security.txt
- group: agent
  href: https://artifacts.apis.io/apostrophe/well-known/apostrophe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apostrophe-well-known.yml
- group: other
  href: https://artifacts.apis.io/apostrophe/hosts/apostrophe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apostrophe-hosts.yml
- group: other
  href: https://artifacts.apis.io/apostrophe/vendors/apostrophe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apostrophe-vendors.yml
- group: auth
  href: https://artifacts.apis.io/apostrophe/security/apostrophe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apostrophe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apostrophe.com/
coverage:
  checked: '2026-12-09'
  detail: apostrophe.com and www.apostrophe.com redirect to the Hims & Hers page www.forhers.com/skin-care, which presents "Women's skincare by Apostrophe" as a Hers product; api.apostrophe.com does not resolve and no developer surface exists on either host.
  evidence:
  - status: 200
    url: https://apostrophe.com/
  - status: 200
    url: https://www.forhers.com/skin-care
  - status: 0
    url: https://api.apostrophe.com/
  - status: 503
    url: https://apostrophe.com/llms.txt
  reason: defunct
  state: none
created: '2026-12-09'
description: 'Apostrophe is a teledermatology brand that offered online prescription skin care, pairing patients with licensed dermatology providers who prescribed personalized acne and anti-aging treatments delivered to the door. Apostrophe was absorbed into Hims & Hers Health: apostrophe.com now redirects to the Hers skin care category page (www.forhers.com/skin-care), which describes Hers women''s skincare as provided in partnership with the clinical expertise of Apostrophe. No public developer API, SDK, OpenAPI, MCP server or developer documentation was found on either host. Originally backed by SignalFire.'
image: https://www.forhers.com/forhims/image/upload/c_scale,dpr_1.0,w_1200/q_auto:good:sensitive/f_png,fl_lossy/v1/Hers/skin/cat/Hers-Skin-CategoryPage-Share
layout: provider
modified: '2026-12-09'
name: Apostrophe
nav: Providers
network: true
overview: Apostrophe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telehealth, Dermatology, Skincare, and Healthcare.
random_paper: 13
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 12.1
      score: 7.2
      weight: 0.15
    base: 7.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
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
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Apostrophe Domain Security
  slug: apostrophe-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: apostrophe
tags:
- Company
- Telehealth
- Dermatology
- Skincare
- Healthcare
- Direct to Consumer
- Acquired
website: https://apostrophe.com/
---
