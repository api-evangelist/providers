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
  href: https://artifacts.apis.io/chroma-medicine/security/chroma-medicine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chroma-medicine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nchromabio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nchromabio.com/privacy-policy/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/chroma-medicine_stock/
- group: other
  href: https://artifacts.apis.io/chroma-medicine/privacy/chroma-medicine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chroma-medicine-privacy-policy.yml
coverage:
  checked: '2026-08-09'
  detail: Chroma Medicine no longer exists as a standalone company — it merged with Nvelop Therapeutics in December 2024 to form nChroma Bio, and chromamedicine.com now 301s to www.nchromabio.com, a six-page WordPress marketing site for a clinical-stage genetic medicines developer with no developer, API, or documentation section.
  evidence:
  - status: 301
    url: https://chromamedicine.com
  - status: 200
    url: https://www.nchromabio.com/
  - status: 404
    url: https://www.nchromabio.com/openapi.json
  - status: 404
    url: https://www.nchromabio.com/.well-known/agent-card.json
  - status: 404
    url: https://www.nchromabio.com/developers
  - status: 404
    url: https://api.github.com/orgs/chromamedicine
  reason: defunct
  state: none
created: '2026-08-09'
description: Chroma Medicine was a Boston-based, clinical-stage biotechnology company developing epigenetic editors — CRISPR-derived medicines that silence or activate genes by writing epigenetic marks rather than cutting DNA — with CRMA-1001, a liver-targeted epigenetic editing therapy for chronic hepatitis B and hepatitis D, as its lead program. In December 2024 it merged with Nvelop Therapeutics, pairing Chroma's epigenetic editors with Nvelop's non-viral in vivo delivery vehicles, to form nChroma Bio with $75 million in new financing. chromamedicine.com now redirects to nchromabio.com. As a therapeutics developer it publishes no developer program, public API, SDK, or machine-readable specification of any kind.
image: https://www.nchromabio.com/wp-content/uploads/2026/03/cropped-nChroma-Isolated-Logo-270x270.jpg
layout: provider
modified: '2026-08-09'
name: Chroma Medicine
nav: Providers
network: true
overview: Chroma Medicine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Genetic Medicine, and Epigenetic Editing.
random_paper: 29
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.29
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chroma-medicine/chroma-medicine-2026-09-02T145036.png
security:
- kind: domain-security
  name: Chroma Medicine Domain Security
  slug: chroma-medicine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chroma-medicine
tags:
- Company
- Biotechnology
- Life Sciences
- Genetic Medicine
- Epigenetic Editing
- Therapeutics
website: https://www.nchromabio.com/
---
