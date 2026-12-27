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
- group: agent
  href: https://artifacts.apis.io/boaoxin/llms/boaoxin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boaoxin-llms.txt
- group: other
  href: https://artifacts.apis.io/boaoxin/hosts/boaoxin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boaoxin-hosts.yml
- group: other
  href: https://artifacts.apis.io/boaoxin/vendors/boaoxin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boaoxin-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.biosion.com/privacy-policy.html
- group: auth
  href: https://artifacts.apis.io/boaoxin/security/boaoxin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boaoxin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.biosion.com
coverage:
  checked: '2026-10-02'
  detail: Boaoxin's website provides no developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://www.biosion.com
  reason: no-developer-program
  state: none
created: '2026-10-02'
description: Boaoxin, operating under the brand Biosion, is a biotechnology company focused on developing innovative antibody‑based therapeutics for immune‑related and oncologic diseases. Leveraging its proprietary H³ antibody discovery platform, SynTracer® high‑throughput internalization platform, and Flexibody® bispecific technology, Biosion aims to address unmet clinical needs with differentiated biologics. The company is headquartered in Nanjing, China, and has raised over $31 million across multiple funding rounds to advance its pipeline.
layout: provider
modified: '2026-10-02'
name: Boaoxin
nav: Providers
network: true
overview: Boaoxin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Antibody Therapeutics, Immunology, Oncology, and China.
random_paper: 32
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 5.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boaoxin/boaoxin-2026-11-03T122102.png
security:
- kind: domain-security
  name: Boaoxin Domain Security
  slug: boaoxin-domain-security
  summary_line: TLSv1.3
slug: boaoxin
tags:
- Biotechnology
- Antibody Therapeutics
- Immunology
- Oncology
- China
website: https://www.biosion.com
---
