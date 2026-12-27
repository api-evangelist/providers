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
  href: https://artifacts.apis.io/kapital-bank/llms/kapital-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kapital-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/kapital-bank/hosts/kapital-bank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kapital-bank-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kapital.com/recursos/terminos-y-condiciones
- group: company
  title: ''
  type: Blog
  url: https://kapital.com/blog/
- group: auth
  href: https://artifacts.apis.io/kapital-bank/security/kapital-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kapital-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kapital.com
coverage:
  checked: '2026-12-18'
  detail: The provider's documentation pages are HTML without a machine‑readable OpenAPI or other contract; attempts to fetch typical spec URLs returned non‑spec responses.
  evidence:
  - status: 200
    url: https://api.kapital.mx/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Kapital Bank is a Mexican financial institution offering corporate credit, foreign exchange, investment services, and digital banking solutions. It provides a range of products including business loans, FX trading, derivatives, and account management for enterprises and individuals. The platform emphasizes online accessibility, multi‑currency operations, and tailored financial products for corporate clients, positioning itself as a modern digital bank in Mexico.
image: https://images.ctfassets.net/vr3zuj968faf/4ukUDPhZ4HcU709aDP2z4W/672ff99991179687f553c2de8c41dbd4/Kapital__1_.webp
layout: provider
modified: '2026-12-17'
name: Kapital Bank
nav: Providers
network: true
overview: 'Kapital Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Financial Services, Mexico, and Digital Banking.


  Kapital Bank''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 20.4
      score: 4.8
      weight: 0.15
    base: 7.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 5.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kapital Bank Domain Security
  slug: kapital-bank-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kapital-bank
tags:
- Company
- Banking
- Financial Services
- Mexico
- Digital Banking
website: https://kapital.com
---
