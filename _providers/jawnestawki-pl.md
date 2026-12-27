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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Jawne Stawki Agentic Access
  operation_count: 7
  slug: jawnestawki-pl-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://jawnestawki.pl/api/v1
  baseurl_source: declared
  description: The Miasta API from Jawne Stawki — 2 operation(s) for miasta.
  name: Jawne Stawki Miasta API
  slug: jawnestawki-pl-miasta-api
- baseURL: https://jawnestawki.pl/api/v1
  baseurl_source: declared
  description: The Porownaj API from Jawne Stawki — 1 operation(s) for porownaj.
  name: Jawne Stawki Porownaj API
  slug: jawnestawki-pl-porownaj-api
- baseURL: https://jawnestawki.pl/api/v1
  baseurl_source: declared
  description: The Rankingi API from Jawne Stawki — 1 operation(s) for rankingi.
  name: Jawne Stawki Rankingi API
  slug: jawnestawki-pl-rankingi-api
- baseURL: https://jawnestawki.pl/api/v1
  baseurl_source: declared
  description: The Status API from Jawne Stawki — 1 operation(s) for status.
  name: Jawne Stawki Status API
  slug: jawnestawki-pl-status-api
- baseURL: https://jawnestawki.pl/api/v1
  baseurl_source: declared
  description: The Zawody API from Jawne Stawki — 2 operation(s) for zawody.
  name: Jawne Stawki Zawody API
  slug: jawnestawki-pl-zawody-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/jawnestawki-pl/capabilities/jawnestawki-pl-capability-edges.yml
  title: Jawne Stawki Business Capability Map
  type: CapabilityMap
  url: capabilities/jawnestawki-pl-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jawnestawki-pl/agentic-access/jawnestawki-pl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jawnestawki-pl-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/jawnestawki-pl/rules/jawnestawki-pl-rules.yml
  title: ''
  type: Spectral
  url: rules/jawnestawki-pl-rules.yml
- group: agent
  href: https://artifacts.apis.io/jawnestawki-pl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jawnestawki-pl/errors/jawnestawki-pl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jawnestawki-pl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jawnestawki-pl/conformance/jawnestawki-pl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jawnestawki-pl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jawnestawki-pl/llms/jawnestawki-pl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jawnestawki-pl-llms.txt
- group: agent
  href: https://artifacts.apis.io/jawnestawki-pl/well-known/jawnestawki-pl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jawnestawki-pl-well-known.yml
- group: other
  href: https://artifacts.apis.io/jawnestawki-pl/hosts/jawnestawki-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jawnestawki-pl-hosts.yml
- group: other
  href: https://artifacts.apis.io/jawnestawki-pl/vendors/jawnestawki-pl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jawnestawki-pl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jawnestawki-pl/security/jawnestawki-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jawnestawki-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jawnestawki.pl/
- group: docs
  title: ''
  type: APIReference
  url: https://jawnestawki.pl/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jawnestawki.pl/prywatnosc
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://jawnestawki.pl/.well-known/agent-skills/index.json
created: '2026-11-12'
description: Jawne Stawki provides a public API delivering aggregated salary data for occupations in Poland, sourced from job postings over the past 90 days and updated daily. The service offers endpoints to search occupations, retrieve salary details by occupation, city, and contract type, all without requiring authentication. Data is provided in JSON format and can be used freely with attribution to jawnestawki.pl.
image: https://jawnestawki.pl/og.png
layout: provider
modified: '2026-11-12'
name: Jawne Stawki
nav: Providers
network: true
overview: 'Jawne Stawki publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Miasta API, Porownaj API, Rankingi API, and 2 more. Tagged areas include Salary, Poland, Job, and Open Data.


  The Jawne Stawki catalog on APIs.io includes 1 Spectral governance ruleset.


  Jawne Stawki''s developer surface includes API reference and 14 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Jawne Stawki API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: jawnestawki-pl-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 13.3
      score: 11.7
      weight: 0.15
    base: 27.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.51
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 47.7
    developer_ergonomics: 13.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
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
  previous_composite: 27.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/jawnestawki-pl/jawnestawki-pl-2026-12-08T221633.png
security:
- kind: domain-security
  name: Jawne Stawki Domain Security
  slug: jawnestawki-pl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 1
skills:
- name: jawnestawki-pl-salaries
  slug: jawnestawki-pl-salaries
  url: https://artifacts.apis.io/jawnestawki-pl/skills/jawnestawki-pl-salaries.md
slug: jawnestawki-pl
tags:
- Salary
- Poland
- Job
- Open Data
website: https://jawnestawki.pl/
---
