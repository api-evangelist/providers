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
api_count: 1
apis:
- description: API information not publicly documented; no machine‑readable specification discovered.
  name: DCN Dx API
  slug: dcn-dx-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/chinadiagnosticmedicalcorporationcdmc/llms/chinadiagnosticmedicalcorporationcdmc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chinadiagnosticmedicalcorporationcdmc-llms.txt
- group: other
  href: https://artifacts.apis.io/chinadiagnosticmedicalcorporationcdmc/hosts/chinadiagnosticmedicalcorporationcdmc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chinadiagnosticmedicalcorporationcdmc-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dcndx.com/terms-conditions-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dcndx.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://dcndx.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://dcndx.com/about-us/team/
- group: auth
  href: https://artifacts.apis.io/chinadiagnosticmedicalcorporationcdmc/security/chinadiagnosticmedicalcorporationcdmc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chinadiagnosticmedicalcorporationcdmc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dcndx.com
coverage:
  checked: '2026-10-08'
  detail: Developer documentation is not publicly accessible; pages require JavaScript rendering and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://dcndx.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-08'
description: DCN Dx (China Diagnostic Medical Corporation) is a Carlsbad, California‑based IVD contract development and manufacturing organization (CDMO) and clinical research organization (CRO). It offers immunoassay development, lateral flow and ELISA production, regulatory consulting, and biospecimen collection services for diagnostic developers pursuing FDA and EU approvals. ISO 13485 and ISO 9001 certified, serving global partners in medical diagnostics.
image: https://eadn-wc02-17242991.nxedge.io/wp-content/uploads/2026/04/DCNDx_OG-share-image_1200×630px_JPG.jpg
layout: provider
modified: '2026-10-08'
name: Chinadiagnosticmedicalcorporationcdmc
nav: Providers
network: true
overview: Chinadiagnosticmedicalcorporationcdmc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IVD, CDMO, CRO, and Diagnostics.
random_paper: 22
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 67.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chinadiagnosticmedicalcorporationcdmc/chinadiagnosticmedicalcorporationcdmc-2026-11-03T124025.png
security:
- kind: domain-security
  name: Chinadiagnosticmedicalcorporationcdmc Domain Security
  slug: chinadiagnosticmedicalcorporationcdmc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chinadiagnosticmedicalcorporationcdmc
tags:
- Company
- IVD
- CDMO
- CRO
- Diagnostics
- California
website: https://dcndx.com
---
