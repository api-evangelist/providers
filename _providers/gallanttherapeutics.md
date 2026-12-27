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
- description: API reference not publicly documented; no machine-readable contract found.
  name: Gallant API
  slug: gallant-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/gallanttherapeutics/hosts/gallanttherapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gallanttherapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/gallanttherapeutics/vendors/gallanttherapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gallanttherapeutics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gallant.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gallant.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.gallant.com/news/
- group: auth
  href: https://artifacts.apis.io/gallanttherapeutics/security/gallanttherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gallanttherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gallant.com
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered on api.gallant.com despite probing common spec paths.
  evidence:
  - status: 0
    url: https://api.gallant.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gallant Therapeutics, operating under the Gallant brand, focuses on regenerative medicine for pets. The company develops ready‑to‑use mesenchymal stromal cell (MSC) therapies that aim to reduce inflammation, promote tissue repair, and restore health at its source. Based in San Diego, Gallant serves veterinary professionals and pet owners with science‑backed treatments, educational resources, and continuing‑education programs. Their mission is to advance veterinary care through innovative cell‑based therapies and to make cutting‑edge research accessible to the veterinary community.
image: https://www.gallant.com/wp-content/uploads/2025/06/Gallant-Featured-Image.png
layout: provider
modified: '2026-12-02'
name: Gallanttherapeutics
nav: Providers
network: true
overview: Gallanttherapeutics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Regenerative Medicine, Veterinary, Biotechnology, and MSC Therapy.
random_paper: 36
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.47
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
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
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
screenshot: https://apis.io/screenshots/gallanttherapeutics/gallanttherapeutics-2026-12-08T211315.png
security:
- kind: domain-security
  name: Gallanttherapeutics Domain Security
  slug: gallanttherapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gallanttherapeutics
tags:
- Company
- Regenerative Medicine
- Veterinary
- Biotechnology
- MSC Therapy
website: https://www.gallant.com
---
