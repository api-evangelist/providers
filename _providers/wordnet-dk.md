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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides a SPARQL endpoint for querying the Danish lexical database.
  name: DanNet API
  slug: dannet-api
- baseURL: https://wordnet.dk
  baseurl_source: declared
  description: DanNet API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: DanNet API
  slug: wordnet-dk-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/wordnet-dk/capabilities/wordnet-dk-capability-edges.yml
  title: DanNet Business Capability Map
  type: CapabilityMap
  url: capabilities/wordnet-dk-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/wordnet-dk/rules/wordnet-dk-rules.yml
  title: ''
  type: Spectral
  url: rules/wordnet-dk-rules.yml
- group: design
  href: https://artifacts.apis.io/wordnet-dk/vocabulary/wordnet-dk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wordnet-dk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wordnet-dk/conformance/wordnet-dk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wordnet-dk-conformance.yml
- group: other
  href: https://artifacts.apis.io/wordnet-dk/hosts/wordnet-dk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wordnet-dk-hosts.yml
- group: auth
  href: https://artifacts.apis.io/wordnet-dk/security/wordnet-dk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wordnet-dk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wordnet.dk/
- group: docs
  title: ''
  type: Documentation
  url: https://wordnet.dk/dannet/
- group: docs
  title: ''
  type: APIReference
  url: https://wordnet.dk/dannet/sparql
- group: start
  title: ''
  type: GettingStarted
  url: https://wordnet.dk/dannet/page/intro-developer
- group: operate
  title: ''
  type: Support
  url: https://wordnet.dk/dannet/page/privacy
- group: company
  title: ''
  type: Blog
  url: https://wordnet.dk/dannet/page/releases
- group: other
  title: ''
  type: Coverage
  url: https://wordnet.dk/dannet/page/intro-developer
created: '2026-11-28'
description: DanNet is a WordNet‑style lexical database for the Danish language, co‑created by the Centre for Language Technology at the University of Copenhagen and the Society for Danish Language and Literature. It provides searchable synsets, RDF data dumps, and a SPARQL endpoint for linguistic research and application development.
layout: provider
modified: '2026-11-28'
name: DanNet
nav: Providers
network: true
overview: 'DanNet is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Language, Lexical, RDF, SPARQL, and Danish.


  The DanNet catalog on APIs.io includes 1 Spectral governance ruleset.


  DanNet''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 8 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: DanNet API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: wordnet-dk-rules
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 18.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.08
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 13.3
    developer_ergonomics: 34.9
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DanNet Domain Security
  slug: wordnet-dk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wordnet-dk
tags:
- Language
- Lexical
- RDF
- SPARQL
- Danish
website: https://wordnet.dk/
---
