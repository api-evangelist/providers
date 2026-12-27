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
  href: https://artifacts.apis.io/allergan/security/allergan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allergan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.allerganaesthetics.com
- group: company
  title: ''
  type: Website
  url: https://www.abbvie.com/allergan.html
- group: agent
  href: https://artifacts.apis.io/allergan/llms/allergan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allergan-llms.txt
description: Allergan was a global pharmaceutical company that developed, manufactured, and commercialized branded therapeutics, devices, and biologic products across medical aesthetics, eye care, central nervous system, and gastroenterology. The company was the maker of Botox (botulinum toxin), Juvederm (injectable filler), CoolSculpting, Alphagan, Vraylar, Linzess, and Ubrelvy. AbbVie completed its $63 billion acquisition of Allergan in May 2020. The company now operates as Allergan Aesthetics, an AbbVie company. Allergan Data Labs, the digital innovation arm, built the Alle loyalty platform serving over 3 million users across nearly 20,000 medical offices and spas in the US, using machine learning for personalized consumer engagement in medical aesthetics. Allergan Aesthetics does not maintain a public developer API program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/allergan.png
layout: provider
modified: '2026-06-20'
name: Allergan
nav: Providers
network: true
overview: Allergan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmaceuticals, Medical Aesthetics, Healthcare, Botox, and Eye Care.
random_paper: 38
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 5
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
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
  previous_composite: 3.6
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
screenshot: https://apis.io/screenshots/allergan/allergan-2026-07-25T195651.png
security:
- kind: domain-security
  name: Allergan Domain Security
  slug: allergan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: allergan
tags:
- Pharmaceuticals
- Medical Aesthetics
- Healthcare
- Botox
- Eye Care
- Central Nervous System
- Fortune 500
website: https://www.allerganaesthetics.com
---
