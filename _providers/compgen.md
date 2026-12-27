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
  href: https://artifacts.apis.io/compgen/llms/compgen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compgen-llms.txt
- group: other
  href: https://artifacts.apis.io/compgen/hosts/compgen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compgen-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.compgen.de/status/default
- group: start
  title: ''
  type: SignUp
  url: https://www.compgen.de/2021/08/register-zu-den-grundbuechern-aus-baden-baden/
- group: auth
  href: https://artifacts.apis.io/compgen/security/compgen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compgen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.compgen.de/
- group: docs
  title: ''
  type: Documentation
  url: https://www.compgen.de/downloadbereich/
- group: operate
  title: ''
  type: Support
  url: https://www.compgen.de/kontakt/
- group: company
  title: ''
  type: Blog
  url: https://www.compgen.de/recherchieren/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.compgen.de/datenschutzerklaerung/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.compgen.de/impressum/
- group: commercial
  href: https://artifacts.apis.io/compgen/terms/compgen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compgen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compgen/privacy/compgen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compgen-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec was discovered on any host.
  evidence:
  - status: 404
    url: https://api.compgen.de/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: CompGen DES / domus.genealogy.net historical building map is a German non-profit association (Verein für Computergenealogie e.V.) that provides free access to genealogical data and historical building information. It operates the domus.genealogy.net platform, offering tools for ancestry and family research, as well as a map of historical buildings across Germany, supporting researchers, historians, and the public with extensive data collections.
image: https://www.compgen.de/wp-content/uploads/2022/03/CompGen_Home5-2.jpg
layout: provider
modified: '2026-10-28'
name: CompGen DES / domus.genealogy.net historical building map
nav: Providers
network: true
overview: 'CompGen DES / domus.genealogy.net historical building map is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Genealogy, History, Data, Non-Profit, and Germany.


  CompGen DES / domus.genealogy.net historical building map''s developer surface includes signup flow, documentation, support, engineering blog, and 9 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.16
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/compgen/compgen-2026-11-03T125008.png
security:
- kind: domain-security
  name: CompGen DES / domus.genealogy.net historical building map Domain Security
  slug: compgen-domain-security
  summary_line: TLSv1.3 · HSTS
slug: compgen
tags:
- Genealogy
- History
- Data
- Non-Profit
- Germany
website: https://www.compgen.de/
---
