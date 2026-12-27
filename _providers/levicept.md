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
  href: https://artifacts.apis.io/levicept/security/levicept-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/levicept-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://levicept.com/
- group: company
  title: ''
  type: About
  url: https://levicept.com/about/
- group: company
  title: ''
  type: Blog
  url: https://levicept.com/news/
- group: operate
  title: ''
  type: Support
  url: https://levicept.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://levicept.com/privacy-policy/
- group: company
  title: ''
  type: Investors
  url: https://levicept.com/investors/
- group: other
  title: ''
  type: Team
  url: https://levicept.com/team/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/levicept-ltd/
- group: other
  href: https://artifacts.apis.io/levicept/privacy/levicept-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/levicept-privacy-policy.yml
coverage:
  checked: '2026-08-25'
  detail: Levicept Ltd is a clinical-stage biopharma developing the LEVI-04 biologic for osteoarthritis pain; its entire web presence is an eleven-page WordPress corporate site (about/science/trials/team/investors/news/contact) with no developer, API or integration page, and STEP 0b contract discovery on both levicept.com and www.levicept.com returned 404 for every OpenAPI, GraphQL, MCP, agent-card and /.well-known path.
  evidence:
  - status: 200
    url: https://levicept.com/
  - status: 404
    url: https://levicept.com/developers
  - status: 404
    url: https://levicept.com/openapi.json
  - status: 404
    url: https://levicept.com/graphql
  - status: 404
    url: https://levicept.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/levicept
  reason: not-a-software-company
  state: none
created: '2026-08-25'
description: 'Levicept Ltd is a UK-based clinical-stage biotechnology company headquartered at Innovation House, Discovery Park in Sandwich, Kent, developing LEVI-04, a fully human chimeric fusion protein combining the Fc fragment of human immunoglobulin G1 with the p75 neurotrophin receptor (p75NTR) for the treatment of chronic pain. LEVI-04 is a first-in-class neurotrophin-3 (NT-3) inhibitor designed to restore neurotrophin homeostasis and deliver analgesia without the use-limiting side effects — notably rapidly progressive osteoarthritis — seen with anti-NGF antibodies. The company completed a 510+ participant Phase II study in osteoarthritis of the knee (NCT05618782) that met all primary and secondary endpoints, published the results in The Lancet in March 2026, and had its IND accepted by the US FDA in January 2026. Levicept is backed by Medicxi, Pfizer Ventures, Gilde Healthcare, Advent Life Sciences and Innovate UK. Levicept is a therapeutics developer, not a software vendor: it operates
  a WordPress corporate website and publishes no API, SDK, developer portal or machine-readable contract of any kind.'
image: https://levicept.com/wp-content/uploads/2024/04/logo-1.png
layout: provider
modified: '2026-08-25'
name: Levicept
nav: Providers
network: true
overview: 'Levicept is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Therapeutics.


  Levicept''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.55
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/levicept/levicept-2026-09-02T150241.png
security:
- kind: domain-security
  name: Levicept Domain Security
  slug: levicept-domain-security
  summary_line: TLSv1.3 · DMARC
slug: levicept
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Therapeutics
- Clinical Trials
- Chronic Pain
- Osteoarthritis
- United Kingdom
website: https://levicept.com/
---
