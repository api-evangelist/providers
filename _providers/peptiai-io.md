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
    agent_skills: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides free JSON, CSV, and RSS feeds of research‑peptide price listings per milligram across vendors.
  name: PeptiAI Prices Data API
  slug: peptiai-prices-data-api
- description: PeptiAI Open Data API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-05); not the provider's own document.
  name: PeptiAI Open Data API
  slug: peptiai-io-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/peptiai-io/rules/peptiai-io-rules.yml
  title: ''
  type: Spectral
  url: rules/peptiai-io-rules.yml
- group: design
  href: https://artifacts.apis.io/peptiai-io/vocabulary/peptiai-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peptiai-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/peptiai-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/peptiai-io/conformance/peptiai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peptiai-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peptiai-io/llms/peptiai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peptiai-io-llms.txt
- group: other
  href: https://artifacts.apis.io/peptiai-io/hosts/peptiai-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peptiai-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/peptiai-io/vendors/peptiai-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peptiai-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peptiai.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peptiai.io/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://peptiai.io/press/
- group: auth
  href: https://artifacts.apis.io/peptiai-io/security/peptiai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peptiai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peptiai.io/open-data/
- group: docs
  title: ''
  type: Documentation
  url: https://peptiai.io/open-data/
- group: docs
  title: ''
  type: APIReference
  url: https://peptiai.io/open-data/
- group: start
  title: ''
  type: GettingStarted
  url: https://peptiai.io/open-data/
- group: operate
  title: ''
  type: Support
  url: https://peptiai.io/disclosure/
coverage:
  checked: '2026-12-05'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL spec found on the provider's domain.
  evidence:
  - status: 404
    url: https://peptiai.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: PeptiAI Open Data provides free, keyless JSON, CSV, and RSS feeds of research‑peptide price listings per milligram across a wide range of vendors. The data is released under a CC BY 4.0 license and refreshed daily, supporting in‑vitro laboratory research for users aged 21+. The service offers price comparison without selling products, earning commission via links. It includes endpoints such as prices.json (23 MB) and catalog.json, and supplies additional resources like methodology, vendor leaderboards, and alerts. This open data initiative aims to enhance transparency and accessibility of peptide pricing for researchers.
image: https://peptiai.io/assets/og-image.0df8ed07.jpg
layout: provider
modified: '2026-12-05'
name: PeptiAI Open Data
nav: Providers
network: true
overview: 'PeptiAI Open Data is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Research, Peptides, and Open Data.


  The PeptiAI Open Data catalog on APIs.io includes 1 Spectral governance ruleset.


  PeptiAI Open Data''s developer surface includes documentation, API reference, getting-started guide, support, and 12 more developer resources.'
plans:
- name: PeptiAI Open Data Plans Pricing
  plan_count: 0
  slug: peptiai-io-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: PeptiAI Open Data API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: peptiai-io-rules
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 13.3
      score: 15.4
      weight: 0.15
    base: 23.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.7
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 38.8
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PeptiAI Open Data Domain Security
  slug: peptiai-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: peptiai-io
tags:
- Company
- Data
- Research
- Peptides
- Open Data
website: https://peptiai.io/open-data/
---
