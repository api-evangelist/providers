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
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: NKO Data Labs Agentic Access
  operation_count: 8
  slug: nkodatalabs-com-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- description: API for checking patent legal state and related operations.
  name: Patent Reality Check API
  slug: patent-reality-check-api
- description: The meta API from NKO Data Labs — 3 operation(s) for meta.
  name: NKO Data Labs Meta API
  slug: nkodatalabs-com-meta-api
- description: The patent_reality_check API from NKO Data Labs — 5 operation(s) for patent_reality_check.
  name: NKO Data Labs Patent Reality Check API
  slug: nkodatalabs-com-patent-reality-check-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/nkodatalabs-com/agentic-access/nkodatalabs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nkodatalabs-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nkodatalabs-com/rules/nkodatalabs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nkodatalabs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nkodatalabs-com/json-ld/nkodatalabs-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nkodatalabs-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nkodatalabs-com/vocabulary/nkodatalabs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nkodatalabs-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nkodatalabs-com/data-model/nkodatalabs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nkodatalabs-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nkodatalabs-com/errors/nkodatalabs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nkodatalabs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nkodatalabs-com/conformance/nkodatalabs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nkodatalabs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nkodatalabs-com/llms/nkodatalabs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nkodatalabs-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nkodatalabs-com/hosts/nkodatalabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nkodatalabs-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/nkodatalabs-com/security/nkodatalabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nkodatalabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nkodatalabs.com/
created: '2026-11-19'
description: NKO Data Labs provides independent industrial reality data, measuring physical changes in real-world assets using public data sources. Their products include landfills measurement, LEI entity verification, EU contract status checks, and AI dataset license monitoring, all delivered with provenance, confidence scores, and clear separation of observed versus inferred information.
image: https://nkodatalabs.com/assets/BUENA.png
jsonld:
- class_count: 5
  name: Nkodatalabs Com Context
  property_count: 12
  slug: nkodatalabs-com-context
layout: provider
modified: '2026-11-19'
name: NKO Data Labs
nav: Providers
network: true
overview: 'NKO Data Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Meta API, Patent Reality Check API, and 1 more. Tagged areas include Data, Industrial, Geospatial, Analytics, and Open Data.


  The NKO Data Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: NKO Data Labs API Rules
  rule_count: 38
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 1
  slug: nkodatalabs-com-rules
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 13.3
      score: 6.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 21.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.54
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 49.1
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: NKO Data Labs Domain Security
  slug: nkodatalabs-com-domain-security
  summary_line: TLSv1.3
slug: nkodatalabs-com
tags:
- Data
- Industrial
- Geospatial
- Analytics
- Open Data
website: https://nkodatalabs.com/
---
