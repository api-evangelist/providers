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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ScrubShifts Agentic Access
  operation_count: 7
  slug: scrubshifts-com-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://scrubshifts.com
  baseurl_source: declared
  description: The Jobs API from ScrubShifts — 2 operation(s) for jobs.
  name: ScrubShifts Jobs API
  slug: scrubshifts-com-jobs-api
- baseURL: https://scrubshifts.com
  baseurl_source: declared
  description: The Pay API from ScrubShifts — 1 operation(s) for pay.
  name: ScrubShifts Pay API
  slug: scrubshifts-com-pay-api
- baseURL: https://scrubshifts.com
  baseurl_source: declared
  description: The Subscriptions API from ScrubShifts — 2 operation(s) for subscriptions.
  name: ScrubShifts Subscriptions API
  slug: scrubshifts-com-subscriptions-api
- baseURL: https://scrubshifts.com
  baseurl_source: declared
  description: The Taxonomy API from ScrubShifts — 1 operation(s) for taxonomy.
  name: ScrubShifts Taxonomy API
  slug: scrubshifts-com-taxonomy-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/scrubshifts-com/capabilities/scrubshifts-com-capability-edges.yml
  title: ScrubShifts Business Capability Map
  type: CapabilityMap
  url: capabilities/scrubshifts-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scrubshifts-com/agentic-access/scrubshifts-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrubshifts-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scrubshifts-com/rules/scrubshifts-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scrubshifts-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scrubshifts-com/json-ld/scrubshifts-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrubshifts-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrubshifts-com/vocabulary/scrubshifts-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrubshifts-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scrubshifts-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scrubshifts-com/data-model/scrubshifts-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrubshifts-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/scrubshifts-com/errors/scrubshifts-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrubshifts-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scrubshifts-com/conformance/scrubshifts-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrubshifts-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scrubshifts-com/llms/scrubshifts-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrubshifts-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/scrubshifts-com/well-known/scrubshifts-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scrubshifts-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scrubshifts-com/hosts/scrubshifts-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrubshifts-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scrubshifts-com/vendors/scrubshifts-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scrubshifts-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://scrubshifts.com/listing/at/inova/registered-nurse-rn-pacu-prn-alexandria-va-400283ee1d01/
- group: auth
  href: https://artifacts.apis.io/scrubshifts-com/security/scrubshifts-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrubshifts-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrubshifts.com/
created: '2026-11-23'
description: ScrubShifts aggregates daily healthcare job listings from over 2,500 employers, providing a centralized platform for nurses, PTs, OTs, SLPs, CNAs and other allied health professionals. Users can browse extensive listings, view salary data, and apply directly through the site, streamlining the job search process in the healthcare sector.
json_schemas:
- name: Job
  property_count: 28
  slug: scrubshifts-com-job
- name: SearchResponse
  property_count: 10
  slug: scrubshifts-com-search-response
jsonld:
- class_count: 4
  name: Scrubshifts Com Context
  property_count: 46
  slug: scrubshifts-com-context
layout: provider
modified: '2026-11-23'
name: ScrubShifts
nav: Providers
network: true
overview: 'ScrubShifts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Jobs API, Pay API, Subscriptions API, and 1 more. Tagged areas include Company, Healthcare, Job, Aggregator, and Nursing.


  The ScrubShifts catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ScrubShifts'' developer surface includes signup flow and 15 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: ScrubShifts API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: scrubshifts-com-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 12.1
      score: 4.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.78
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 1.7
    discoverability: 80.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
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
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ScrubShifts Domain Security
  slug: scrubshifts-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: scrubshifts-jobs
  slug: scrubshifts-com-scrubshifts-jobs
  url: https://artifacts.apis.io/scrubshifts-com/skills/scrubshifts-com-scrubshifts-jobs.md
slug: scrubshifts-com
tags:
- Company
- Healthcare
- Job
- Aggregator
- Nursing
website: https://scrubshifts.com/
---
