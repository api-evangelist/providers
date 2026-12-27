---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Electronics Architect Agentic Access
  operation_count: 25
  slug: electronics-architect-com-agentic-access
  summary_line: 25 operations · 15 acting
api_count: 1
apis:
- baseURL: https://electronics-architect.com
  baseurl_source: declared
  description: The key and its account.
  name: Electronics Architect Account API
  slug: electronics-architect-com-account-api
- baseURL: https://electronics-architect.com
  baseurl_source: declared
  description: The editor's AI features on the account's included quota. Requires the `ai` scope.
  name: Electronics Architect AI API
  slug: electronics-architect-com-ai-api
- baseURL: https://electronics-architect.com
  baseurl_source: declared
  description: What changed between two designs and what it did — the change → compare → export loop an agent iterates. Solving both sides is unmetered; the optional Monte Carlo half is two metered runs.
  name: Electronics Architect Compare API
  slug: electronics-architect-com-compare-api
- baseURL: https://electronics-architect.com
  baseurl_source: declared
  description: Cloud designs — the same rows "Save to Cloud" writes, so agent output appears in My Designs / Team Designs.
  name: Electronics Architect Designs API
  slug: electronics-architect-com-designs-api
- baseURL: https://electronics-architect.com
  baseurl_source: declared
  description: 'Bill of materials, design JSON, the solved result and the machine-readable report. Every export carries `attribution` — the solver release, the design fingerprint, the date and a verify URL — and the '
  name: Electronics Architect Exports API
  slug: electronics-architect-com-exports-api
- baseURL: https://electronics-architect.com
  baseurl_source: declared
  description: Monte Carlo runs too long for one request (ADR-0012). A job runs in slices of a few seconds (3 s of trials; allow up to 5 s per request), one inside the request that creates it and one inside each pol
  name: Electronics Architect Jobs API
  slug: electronics-architect-com-jobs-api
- baseURL: https://electronics-architect.com
  baseurl_source: declared
  description: The part library — parametric simulation models (Vin range, Vout, Imax, dropout, Iq, efficiency handles, thermal, ratings) for real parts, ready to paste into a node's properties. Read from the databa
  name: Electronics Architect Library API
  slug: electronics-architect-com-library-api
- baseURL: https://electronics-architect.com
  baseurl_source: declared
  description: Validate and solve designs, and grade them against a derating standard. Solving and derating are synchronous; unmetered on Pro and Team, and counted toward the Free plan's 10 a month.
  name: Electronics Architect Solve API
  slug: electronics-architect-com-solve-api
- baseURL: https://electronics-architect.com
  baseurl_source: declared
  description: The design templates that ship with the editor — starting points to solve as-is or edit and save. Static and cacheable.
  name: Electronics Architect Templates API
  slug: electronics-architect-com-templates-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/electronics-architect-com/capabilities/electronics-architect-com-capability-edges.yml
  title: Electronics Architect Business Capability Map
  type: CapabilityMap
  url: capabilities/electronics-architect-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/electronics-architect-com/agentic-access/electronics-architect-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/electronics-architect-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/electronics-architect-com/rules/electronics-architect-com-rules.yml
  title: ''
  type: Spectral
  url: rules/electronics-architect-com-rules.yml
- group: design
  href: https://artifacts.apis.io/electronics-architect-com/json-ld/electronics-architect-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/electronics-architect-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/electronics-architect-com/vocabulary/electronics-architect-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/electronics-architect-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/electronics-architect-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/electronics-architect-com/data-model/electronics-architect-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/electronics-architect-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/electronics-architect-com/changelog/electronics-architect-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/electronics-architect-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/electronics-architect-com/conventions/electronics-architect-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/electronics-architect-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/electronics-architect-com/conventions/electronics-architect-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/electronics-architect-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/electronics-architect-com/errors/electronics-architect-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/electronics-architect-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/electronics-architect-com/conformance/electronics-architect-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/electronics-architect-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/electronics-architect-com/llms/electronics-architect-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/electronics-architect-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/electronics-architect-com/well-known/electronics-architect-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/electronics-architect-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/electronics-architect-com/hosts/electronics-architect-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/electronics-architect-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/electronics-architect-com/authentication/electronics-architect-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/electronics-architect-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/electronics-architect-com/security/electronics-architect-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electronics-architect-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://electronics-architect.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://electronics-architect.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://electronics-architect.com/developers/api
- group: commercial
  title: ''
  type: Pricing
  url: https://electronics-architect.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://electronics-architect.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://electronics-architect.com/privacy.html
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://electronics-architect.com/v1/openapi.json
  - status: 401
    url: https://electronics-architect.com/mcp
  - status: 200
    url: https://electronics-architect.com/
  reason: partner-login
  state: gated
created: '2026-11-06'
description: Electronics Architect provides a web‑based platform for designing power distribution trees. Users can draw schematics, calculate voltage, current, loss and efficiency, and receive warnings similar to bench‑level testing. Features include Monte Carlo analysis, DigiKey parts integration, BOM generation and PDF export, helping engineers optimise rail designs quickly and accurately.
image: https://electronics-architect.com/images/og-preview.png
json_schemas:
- name: CompareResponse
  property_count: 9
  slug: electronics-architect-com-compare-response
- name: DeratingResponse
  property_count: 2
  slug: electronics-architect-com-derating-response
- name: DesignCreated
  property_count: 5
  slug: electronics-architect-com-design-created
- name: DesignList
  property_count: 2
  slug: electronics-architect-com-design-list
- name: DesignRecord
  property_count: 7
  slug: electronics-architect-com-design-record
- name: Design
  property_count: 0
  slug: electronics-architect-com-design
- name: DesignUpdated
  property_count: 6
  slug: electronics-architect-com-design-updated
- name: Export
  property_count: 6
  slug: electronics-architect-com-export
- name: JobResponse
  property_count: 3
  slug: electronics-architect-com-job-response
- name: Me
  property_count: 4
  slug: electronics-architect-com-me
- name: MonteCarloResponse
  property_count: 2
  slug: electronics-architect-com-monte-carlo-response
- name: PartModel
  property_count: 12
  slug: electronics-architect-com-part-model
- name: ShareLink
  property_count: 5
  slug: electronics-architect-com-share-link
- name: TemplateList
  property_count: 3
  slug: electronics-architect-com-template-list
- name: TemplateRecord
  property_count: 3
  slug: electronics-architect-com-template-record
jsonld:
- class_count: 35
  name: Electronics Architect Com Context
  property_count: 121
  slug: electronics-architect-com-context
layout: provider
modified: '2026-11-06'
name: Electronics Architect
nav: Providers
network: true
overview: 'Electronics Architect publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, AI API, Compare API, and 6 more. Tagged areas include Company, Power Design, Electrical Engineering, Software-as-a-Service, and Simulation.


  The Electronics Architect catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Electronics Architect''s developer surface includes changelog, authentication, documentation, pricing, and 19 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Electronics Architect API Rules
  rule_count: 63
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 9
  slug: electronics-architect-com-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 43.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.53
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Electronics Architect Authentication
  slug: electronics-architect-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Electronics Architect Domain Security
  slug: electronics-architect-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: electronics-architect-com
tags:
- Company
- Power Design
- Electrical Engineering
- Software-as-a-Service
- Simulation
website: https://electronics-architect.com/
---
