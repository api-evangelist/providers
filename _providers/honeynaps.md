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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/honeynaps/llms/honeynaps-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honeynaps-llms.txt
- group: agent
  href: https://artifacts.apis.io/honeynaps/well-known/honeynaps-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/honeynaps-well-known.yml
- group: other
  href: https://artifacts.apis.io/honeynaps/hosts/honeynaps-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honeynaps-hosts.yml
- group: other
  href: https://artifacts.apis.io/honeynaps/vendors/honeynaps-vendors.yml
  title: ''
  type: Vendors
  url: vendors/honeynaps-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.honeynaps.com/blog
- group: auth
  href: https://artifacts.apis.io/honeynaps/security/honeynaps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honeynaps-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.honeynaps.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.honeynaps.com/mcp
  - status: 200
    url: https://www.honeynaps.com
  - status: 403
    url: https://equityzen.com/company/honeynaps
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: HoneyNaps is a Korean‑based digital health company developing AI‑powered sleep diagnostics and bio‑signal monitoring platforms. Their SOMNUM technology enables real‑time sleep bio‑signal analysis, disease prediction, and therapeutic care for sleep disorders. HoneyNaps serves medical professionals worldwide through platforms in South Korea, the USA, and research collaborations, aiming to advance 4P medicine – prevention, prediction, participation, and personalization.
layout: provider
modified: '2026-12-03'
name: HoneyNaps
nav: Providers
network: true
overview: 'HoneyNaps is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Health, Artificial Intelligence, Sleep Diagnostics, Bio-signal Monitoring, and South Korea.


  HoneyNaps'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 5.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 4.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honeynaps/honeynaps-2026-12-08T214950.png
security:
- kind: domain-security
  name: HoneyNaps Domain Security
  slug: honeynaps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: honeynaps
tags:
- Digital Health
- Artificial Intelligence
- Sleep Diagnostics
- Bio-signal Monitoring
- South Korea
website: https://www.honeynaps.com
---
