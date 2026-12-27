---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- description: Read‑only HTTP API for orthotomeo providing scripture lookup and citation data.
  name: Orthotomeo API
  slug: orthotomeo-api
- description: 'Orthotomeo API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Orthotomeo API
  slug: orthotomeo-app-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/orthotomeo-app/rules/orthotomeo-app-rules.yml
  title: ''
  type: Spectral
  url: rules/orthotomeo-app-rules.yml
- group: design
  href: https://artifacts.apis.io/orthotomeo-app/json-ld/orthotomeo-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orthotomeo-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/orthotomeo-app/vocabulary/orthotomeo-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orthotomeo-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/orthotomeo-app/data-model/orthotomeo-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orthotomeo-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/orthotomeo-app/conformance/orthotomeo-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orthotomeo-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orthotomeo-app/llms/orthotomeo-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orthotomeo-app-llms.txt
- group: other
  href: https://artifacts.apis.io/orthotomeo-app/hosts/orthotomeo-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orthotomeo-app-hosts.yml
- group: auth
  href: https://artifacts.apis.io/orthotomeo-app/security/orthotomeo-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orthotomeo-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orthotomeo.app/
- group: docs
  title: ''
  type: Documentation
  url: https://orthotomeo.app/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://orthotomeo.app/app/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jrainsberger/orthotomeo
- group: company
  title: ''
  type: Blog
  url: https://jrainsberger.substack.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/in/justin-rainsberger
coverage:
  checked: '2026-11-20'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://orthotomeo.app/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Orthotomeo provides a public, open‑source scripture study engine that offers a cited corpus for AI‑assisted study. It lets users look up any word in the Greek New Testament, Hebrew Old Testament, or Septuagint with full citations to source files, grammar, and manuscript data. The service is read‑only, requires no authentication, and is rate‑limited per day. It also offers an MCP endpoint for integration with AI assistants, enabling complete‑or‑fail concordance searches without summarization or paraphrasing.
image: https://orthotomeo.app/static/og-image.png
json_schemas:
- name: GetConcordResponse
  property_count: 3
  slug: orthotomeo-app-get-concord-response
jsonld:
- class_count: 1
  name: Orthotomeo App Context
  property_count: 3
  slug: orthotomeo-app-context
layout: provider
modified: '2026-11-20'
name: Orthotomeo
nav: Providers
network: true
overview: 'Orthotomeo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Scripture, Artificial Intelligence, Open Source, Corpus, and Study.


  The Orthotomeo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Orthotomeo''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Orthotomeo API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: orthotomeo-app-rules
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 18.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.3
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 19.6
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 17.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orthotomeo Domain Security
  slug: orthotomeo-app-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: orthotomeo-app
tags:
- Scripture
- Artificial Intelligence
- Open Source
- Corpus
- Study
website: https://orthotomeo.app/
---
