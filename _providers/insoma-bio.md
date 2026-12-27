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
- group: other
  href: https://artifacts.apis.io/insoma-bio/hosts/insoma-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/insoma-bio-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://insomabio.com/news
- group: other
  title: ''
  type: Leadership
  url: https://insomabio.com/team
- group: auth
  href: https://artifacts.apis.io/insoma-bio/security/insoma-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insoma-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.insomabio.com/
coverage:
  checked: '2026-12-23'
  detail: All attempted OpenAPI spec URLs on api.insomabio.com returned no response, and no documentation host is known.
  evidence:
  - status: 0
    url: https://api.insomabio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: InSoma Bio develops bio‑inspired materials for reconstructive plastic surgery, enabling surgeons to use a patient’s own tissue instead of synthetic implants. Their Fractomer Biomatrix provides tissue‑supportive, thermally‑activated scaffolds designed at the genetic level. The company, founded by Dr. Stefan Roberts and Dr. Ashutosh Chilkoti, is based in Durham, NC and is backed by Y‑Combinator.
image: https://insomabio.com/wp-content/uploads/2021/01/InSomaBio_OG_Image.png
layout: provider
modified: '2026-12-17'
name: inSoma Bio
nav: Providers
network: true
overview: inSoma Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bioengineering, Medical Devices, Tissue Scaffolds, and Reconstructive Surgery.
random_paper: 6
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 1.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: inSoma Bio Domain Security
  slug: insoma-bio-domain-security
  summary_line: TLSv1.3
slug: insoma-bio
tags:
- Company
- Bioengineering
- Medical Devices
- Tissue Scaffolds
- Reconstructive Surgery
website: https://www.insomabio.com/
---
