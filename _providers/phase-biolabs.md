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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/phase-biolabs/hosts/phase-biolabs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phase-biolabs-hosts.yml
- group: auth
  href: https://artifacts.apis.io/phase-biolabs/security/phase-biolabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phase-biolabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.phasebiolabs.com/
- group: company
  title: ''
  type: Blog
  url: https://phasebiolabs.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phasebiolabs.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phasebiolabs.com/terms-of-service
coverage:
  checked: '2026-12-23'
  detail: Phase Biolabs sells a bolt-on gas-fermentation unit that turns industrial CO2 into ethanol; its Framer marketing site (home, technology, valorise, about, career, contact, blog, legal) links no developer portal, docs host or API, and contract probes on phasebiolabs.com, www.phasebiolabs.com and api.phasebiolabs.com found nothing.
  evidence:
  - status: 200
    url: https://www.phasebiolabs.com/
  - status: 200
    url: https://phasebiolabs.com/sitemap.xml
  - status: 404
    url: https://phasebiolabs.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Phase Biolabs (Phase Biolabs Ltd, UK Companies House No. 12602104) is a Y Combinator-backed UK industrial biotechnology company that converts waste CO2 emissions directly into ethanol and other carbon-neutral chemicals and e-fuels using gas fermentation with a new biocatalyst, delivered as a bolt-on unit retrofitted to existing industrial plants. It publishes no public API, developer portal or machine-readable contract; its web presence is a marketing site with a blog and legal pages.
layout: provider
modified: '2026-12-23'
name: Phase Biolabs
nav: Providers
network: true
overview: 'Phase Biolabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Carbon Capture, Climate Tech, and Fermentation.


  Phase Biolabs'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.5
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Phase Biolabs Domain Security
  slug: phase-biolabs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: phase-biolabs
tags:
- Company
- Biotechnology
- Carbon Capture
- Climate Tech
- Fermentation
- Chemicals
website: https://www.phasebiolabs.com/
---
