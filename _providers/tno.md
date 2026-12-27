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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: TNO Agentic Access
  operation_count: 18
  slug: tno-agentic-access
  summary_line: 18 operations · 12 acting
api_count: 4
apis:
- baseURL: http://localhost:8280/rest
  baseurl_source: declared
  description: The ker API from TNO — 3 operation(s) for ker.
  name: TNO Ker API
  slug: tno-ker-api
- baseURL: http://localhost:8280/rest
  baseurl_source: declared
  description: The knowledge interaction life cycle API from TNO — 1 operation(s) for knowledge interaction life cycle.
  name: TNO knowledge interaction life cycle API
  slug: tno-knowledge-interaction-life-cycle-api
- baseURL: http://localhost:8280/rest
  baseurl_source: declared
  description: The proactive API from TNO — 2 operation(s) for proactive.
  name: TNO Proactive API
  slug: tno-proactive-api
- baseURL: http://localhost:8280/rest
  baseurl_source: declared
  description: The reactive API from TNO — 1 operation(s) for reactive.
  name: TNO Reactive API
  slug: tno-reactive-api
- baseURL: http://localhost:8280/rest
  baseurl_source: declared
  description: The smart connector lease API from TNO — 1 operation(s) for smart connector lease.
  name: TNO smart connector lease API
  slug: tno-smart-connector-lease-api
- baseURL: http://localhost:8280/rest
  baseurl_source: declared
  description: The smart connector life cycle API from TNO — 2 operation(s) for smart connector life cycle.
  name: TNO smart connector life cycle API
  slug: tno-smart-connector-life-cycle-api
- baseURL: http://localhost:8280/rest
  baseurl_source: declared
  description: The version info API from TNO — 1 operation(s) for version info.
  name: TNO version info API
  slug: tno-version-info-api
artifact_total: 18
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.tno.nl/
- group: agent
  href: https://artifacts.apis.io/tno/agentic-access/tno-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tno-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tno/rules/tno-rules.yml
  title: ''
  type: Spectral
  url: rules/tno-rules.yml
- group: design
  href: https://artifacts.apis.io/tno/json-ld/tno-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tno-context.jsonld
- group: design
  href: https://artifacts.apis.io/tno/vocabulary/tno-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tno-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tno/data-model/tno-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tno-data-model.yml
- group: design
  href: https://artifacts.apis.io/tno/errors/tno-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tno-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tno/conformance/tno-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tno-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tno/llms/tno-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tno-llms.txt
- group: other
  href: https://artifacts.apis.io/tno/hosts/tno-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tno-hosts.yml
- group: other
  href: https://artifacts.apis.io/tno/vendors/tno-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tno-vendors.yml
- group: build
  href: https://artifacts.apis.io/tno/packages/tno-packages.yml
  title: ''
  type: SDKs
  url: packages/tno-packages.yml
- group: build
  href: https://artifacts.apis.io/tno/packages/tno-packages.yml
  title: ''
  type: Packages
  url: packages/tno-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.tno.nl/en/
- group: auth
  href: https://artifacts.apis.io/tno/security/tno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tno-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TNO
- group: docs
  title: ''
  type: Documentation
  url: https://docs.knowledge-engine.eu
- group: company
  title: ''
  type: Blog
  url: https://www.tno.nl/nl/newsroom/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tno.nl/nl/over-tno/contact/corporate-legal/privacystatement/
created: '2026-11-24'
description: TNO (Nederlandse Organisatie voor Toegepast Natuurwetenschappelijk Onderzoek, the Netherlands Organisation for Applied Scientific Research) is an independent Dutch research organisation. It operates no public hosted API; its machine-readable surfaces are open-source software it publishes on GitHub, notably the Knowledge Engine (a self-hosted semantic interoperability runtime with a Smart Connector REST API and a Knowledge Directory API), plus 47 Python research libraries on PyPI for secure multi-party computation, federated learning, quantum computing and synthetic data.
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: AskResult
  property_count: 3
  slug: tno-ask-result
- name: HandleResponse
  property_count: 3
  slug: tno-handle-response
- name: KnowledgeEngineRuntimeConnectionDetails
  property_count: 5
  slug: tno-knowledge-engine-runtime-connection-details
- name: KnowledgeInteractionBase
  property_count: 6
  slug: tno-knowledge-interaction-base
- name: KnowledgeInteractionWithId
  property_count: 1
  slug: tno-knowledge-interaction-with-id
- name: PostResult
  property_count: 2
  slug: tno-post-result
- name: SmartConnector
  property_count: 5
  slug: tno-smart-connector
jsonld:
- class_count: 15
  name: Tno Context
  property_count: 38
  slug: tno-context
layout: provider
modified: '2026-11-24'
name: TNO
nav: Providers
network: true
overview: 'TNO publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Ker API, knowledge interaction life cycle API, Proactive API, and 4 more. Tagged areas include Company, Research, Netherlands, Interoperability, and Semantic Web.


  The TNO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TNO''s developer surface includes documentation, engineering blog, and 17 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: TNO API Rules
  rule_count: 33
  severity_counts:
    error: 30
    hint: 0
    info: 2
    warn: 1
  slug: tno-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 15.1
      score: 12.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.62
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 56.1
    developer_ergonomics: 18.6
    discoverability: 69.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: TNO Domain Security
  slug: tno-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tno
tags:
- Company
- Research
- Netherlands
- Interoperability
- Semantic Web
- Multi-Party Computation
- Quantum Computing
- Open Source
website: https://www.tno.nl/en/
---
