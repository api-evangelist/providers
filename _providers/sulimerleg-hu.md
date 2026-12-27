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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SuliMérleg Agentic Access
  operation_count: 6
  slug: sulimerleg-hu-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: Magyar középiskolák érettségi eredményei (KIR) API
  name: SuliMérleg API
  slug: sulim-rleg
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/sulimerleg-hu/agentic-access/sulimerleg-hu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sulimerleg-hu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sulimerleg-hu/rules/sulimerleg-hu-rules.yml
  title: ''
  type: Spectral
  url: rules/sulimerleg-hu-rules.yml
- group: design
  href: https://artifacts.apis.io/sulimerleg-hu/conformance/sulimerleg-hu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sulimerleg-hu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sulimerleg-hu/llms/sulimerleg-hu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sulimerleg-hu-llms.txt
- group: agent
  href: https://artifacts.apis.io/sulimerleg-hu/well-known/sulimerleg-hu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sulimerleg-hu-well-known.yml
- group: other
  href: https://artifacts.apis.io/sulimerleg-hu/hosts/sulimerleg-hu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sulimerleg-hu-hosts.yml
- group: other
  href: https://artifacts.apis.io/sulimerleg-hu/vendors/sulimerleg-hu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sulimerleg-hu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sulimerleg-hu/security/sulimerleg-hu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sulimerleg-hu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sulimerleg.hu/
created: '2026-11-25'
description: SuliMérleg provides a comprehensive online platform aggregating Hungarian secondary school graduation results and rankings. It offers searchable databases of exam outcomes dating from 2017 to 2026, detailed school performance statistics, and tools for prospective students to explore admission timelines, city-based school listings, and specialized guidance for university entrance exams. The service includes maps, rankings for primary, secondary, and technical schools, as well as up-to-date information on enrollment periods and exam preparation resources.
image: https://sulimerleg.hu/assets/og.png
layout: provider
modified: '2026-11-25'
name: SuliMérleg
nav: Providers
network: true
overview: 'SuliMérleg is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Data, Hungary, Schools, and Rankings.


  The SuliMérleg catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: SuliMérleg API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: sulimerleg-hu-rules
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.9
      facet: regulatory
      mean: 18.4
      score: 5.7
      weight: 0.15
    base: 10.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.67
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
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
  previous_composite: 8.7
  provenance:
    agentic_access: derived
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SuliMérleg Domain Security
  slug: sulimerleg-hu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sulimerleg-hu
tags:
- Education
- Data
- Hungary
- Schools
- Rankings
- Company
website: https://sulimerleg.hu/
---
