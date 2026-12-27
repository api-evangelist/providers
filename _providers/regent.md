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
  href: https://artifacts.apis.io/regent/security/regent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.regentcraft.com
- group: operate
  title: ''
  type: Support
  url: https://www.regentcraft.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.regentcraft.com/newsroom
- group: operate
  title: ''
  type: FAQ
  url: https://www.regentcraft.com/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/31330003
- group: agent
  href: https://artifacts.apis.io/regent/llms/regent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/regent-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/regentcraft/
- group: other
  href: https://artifacts.apis.io/regent/privacy/regent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/regent-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: REGENT Craft manufactures physical Seaglider vessels, not software — its Webflow site has no developer, docs or API section anywhere in its 320-URL sitemap, and every OpenAPI, GraphQL and /.well-known/ probe on both www.regentcraft.com and defense.regentcraft.com 404s; the one machine-readable thing it publishes is a hand-authored llms.txt at the site root describing the company and its vessels.
  evidence:
  - status: 200
    url: https://www.regentcraft.com/llms.txt
  - status: 404
    url: https://www.regentcraft.com/openapi.json
  - status: 404
    url: https://www.regentcraft.com/.well-known/api-catalog
  - status: 404
    url: https://defense.regentcraft.com/openapi.json
  - status: 200
    url: https://www.regentcraft.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'REGENT Craft Inc. is a Rhode Island maritime mobility manufacturer building the Seaglider, an all-electric wing-in-ground-effect (WIG) vessel that floats on its hull, hydrofoils, and then flies within a wingspan of the water''s surface at up to 180 mph. The company builds the 12-passenger Viceroy, the larger Monarch, and the uncrewed Squire defense drone, and operates a defense product line for ISR, contested logistics and MEDEVAC missions. REGENT is a vehicle manufacturer rather than a software company: it publishes no developer program, no public API and no machine-readable API contract. It does serve a real, hand-authored llms.txt at its website root, which is the only machine-readable artifact on its public surface.'
image: https://cdn.prod.website-files.com/602ad05d28b6c66eb7baa871/69e7a8ff625bdd33565c703d_OG-min.jpg
layout: provider
modified: '2026-08-26'
name: REGENT Craft
nav: Providers
network: true
overview: 'REGENT Craft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Maritime, Aviation, and Electric Vehicles.


  REGENT Craft''s developer surface includes support, engineering blog, FAQ, and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/regent/regent-2026-09-02T153241.png
security:
- kind: domain-security
  name: REGENT Craft Domain Security
  slug: regent-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: regent
tags:
- Company
- Transportation
- Maritime
- Aviation
- Electric Vehicles
- Defense
- Manufacturing
- Mobility
website: https://www.regentcraft.com
---
