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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: IdősotthonMérleg Agentic Access
  operation_count: 4
  slug: idosotthonmerleg-hu-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://idosotthonmerleg.hu
  baseurl_source: declared
  description: The Cities API from IdősotthonMérleg — 1 operation(s) for cities.
  name: IdősotthonMérleg Cities API
  slug: idosotthonmerleg-hu-cities-api
- baseURL: https://idosotthonmerleg.hu
  baseurl_source: declared
  description: The Cities.json API from IdősotthonMérleg — 1 operation(s) for cities.json.
  name: IdősotthonMérleg Cities.json API
  slug: idosotthonmerleg-hu-cities-json-api
- baseURL: https://idosotthonmerleg.hu
  baseurl_source: declared
  description: The Homes API from IdősotthonMérleg — 1 operation(s) for homes.
  name: IdősotthonMérleg Homes API
  slug: idosotthonmerleg-hu-homes-api
- baseURL: https://idosotthonmerleg.hu
  baseurl_source: declared
  description: The Homes.json API from IdősotthonMérleg — 1 operation(s) for homes.json.
  name: IdősotthonMérleg Homes.json API
  slug: idosotthonmerleg-hu-homes-json-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/idosotthonmerleg-hu/agentic-access/idosotthonmerleg-hu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/idosotthonmerleg-hu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/idosotthonmerleg-hu/rules/idosotthonmerleg-hu-rules.yml
  title: ''
  type: Spectral
  url: rules/idosotthonmerleg-hu-rules.yml
- group: design
  href: https://artifacts.apis.io/idosotthonmerleg-hu/conformance/idosotthonmerleg-hu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/idosotthonmerleg-hu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/idosotthonmerleg-hu/llms/idosotthonmerleg-hu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/idosotthonmerleg-hu-llms.txt
- group: agent
  href: https://artifacts.apis.io/idosotthonmerleg-hu/well-known/idosotthonmerleg-hu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/idosotthonmerleg-hu-well-known.yml
- group: other
  href: https://artifacts.apis.io/idosotthonmerleg-hu/hosts/idosotthonmerleg-hu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/idosotthonmerleg-hu-hosts.yml
- group: other
  href: https://artifacts.apis.io/idosotthonmerleg-hu/vendors/idosotthonmerleg-hu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/idosotthonmerleg-hu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/idosotthonmerleg-hu/security/idosotthonmerleg-hu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idosotthonmerleg-hu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://idosotthonmerleg.hu/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://idosotthonmerleg.hu/.well-known/agent-skills/index.json
created: '2026-11-12'
description: IdősotthonMérleg egy magyar nyelvű online kereső és adatbázis, amely a hivatalos szolgáltatói nyilvántartásból származó, 966 idősotthon és gondozóház részletes adatait (hely, kapacitás, fenntartó, ellátási terület) egy helyen mutatja be. A platform naprakész információkat nyújt a felhasználók számára, segítve a megfelelő intézmény kiválasztását, és nyilvános API-t biztosít az adatok lekérdezéséhez.
image: https://idosotthonmerleg.hu/assets/og.png
layout: provider
modified: '2026-11-12'
name: IdősotthonMérleg
nav: Providers
network: true
overview: 'IdősotthonMérleg publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Cities API, Cities.json API, Homes API, and 1 more. Tagged areas include Company, Data, Healthcare, Hungary, and Elderly.


  The IdősotthonMérleg catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: IdősotthonMérleg API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: idosotthonmerleg-hu-rules
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 12.1
      score: 4.6
      weight: 0.15
    base: 22.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.71
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 44.0
    developer_ergonomics: 6.3
    discoverability: 83.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - hungary
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/idosotthonmerleg-hu/idosotthonmerleg-hu-2026-12-08T215849.png
security:
- kind: domain-security
  name: IdősotthonMérleg Domain Security
  slug: idosotthonmerleg-hu-domain-security
  summary_line: TLSv1.3
slug: idosotthonmerleg-hu
tags:
- Company
- Data
- Healthcare
- Hungary
- Elderly
website: https://idosotthonmerleg.hu/
---
