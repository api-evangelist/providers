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
  href: https://artifacts.apis.io/celaidtherapeutics/hosts/celaidtherapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/celaidtherapeutics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/celaidtherapeutics/security/celaidtherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celaidtherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://celaidtx.com/en/
- group: company
  title: ''
  type: About
  url: https://celaidtx.com/en/about/
- group: docs
  title: ''
  type: Documentation
  url: https://celaidtx.com/en/tech/technology/
- group: operate
  title: ''
  type: Contact
  url: https://celaidtx.com/en/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://celaidtx.com/en/privacy/
- group: other
  href: https://artifacts.apis.io/celaidtherapeutics/privacy/celaidtherapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/celaidtherapeutics-privacy-policy.yml
coverage:
  checked: '2026-10-07'
  detail: Documentation pages are HTML rendered by JavaScript with no machine‑readable OpenAPI or other contract discovered.
  evidence:
  - status: 200
    url: https://celaidtx.com/en/tech/technology/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-07'
description: Celaidtherapeutics is a Japan‑based biotechnology company developing cell therapy products using cord‑blood‑derived hematopoietic stem cells. The firm aims to provide alternative treatments to bone‑marrow transplantation, focusing on leukemia, other blood cancers, and genetic disorders. It operates from Tokyo and collaborates with academic institutions and pharmaceutical partners.
image: https://celaidtx.com/wp/wp-content/themes/celaid/img/ogp_en.jpg
layout: provider
modified: '2026-10-07'
name: Celaidtherapeutics
nav: Providers
network: true
overview: 'Celaidtherapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cell Therapy, Hematopoietic Stem Cells, Regenerative Medicine, Drug Discovery, and Blood Cancer.


  Celaidtherapeutics'' developer surface includes documentation and 7 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.86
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/celaidtherapeutics/celaidtherapeutics-2026-11-03T123554.png
security:
- kind: domain-security
  name: Celaidtherapeutics Domain Security
  slug: celaidtherapeutics-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: celaidtherapeutics
tags:
- Cell Therapy
- Hematopoietic Stem Cells
- Regenerative Medicine
- Drug Discovery
- Blood Cancer
- Genetic Disorders
website: https://celaidtx.com/en/
---
