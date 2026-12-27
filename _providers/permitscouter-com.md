---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Permit Scouter Agentic Access
  operation_count: 8
  slug: permitscouter-com-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://api.permitscouter.com
  baseurl_source: declared
  description: The Contractors API from Permit Scouter — 1 operation(s) for contractors.
  name: Permit Scouter Contractors API
  slug: permitscouter-com-contractors-api
- baseURL: https://api.permitscouter.com
  baseurl_source: declared
  description: The Coverage API from Permit Scouter — 1 operation(s) for coverage.
  name: Permit Scouter Coverage API
  slug: permitscouter-com-coverage-api
- baseURL: https://api.permitscouter.com
  baseurl_source: declared
  description: The Health API from Permit Scouter — 1 operation(s) for health.
  name: Permit Scouter Health API
  slug: permitscouter-com-health-api
- baseURL: https://api.permitscouter.com
  baseurl_source: declared
  description: The Permit Scouter API from Permit Scouter — 1 operation(s) for permit scouter.
  name: Permit Scouter Permit Scouter API
  slug: permitscouter-com-permit-scouter-api
- baseURL: https://api.permitscouter.com
  baseurl_source: declared
  description: The Permits API from Permit Scouter — 2 operation(s) for permits.
  name: Permit Scouter Permits API
  slug: permitscouter-com-permits-api
- baseURL: https://api.permitscouter.com
  baseurl_source: declared
  description: The Properties API from Permit Scouter — 1 operation(s) for properties.
  name: Permit Scouter Properties API
  slug: permitscouter-com-properties-api
- baseURL: https://api.permitscouter.com
  baseurl_source: declared
  description: The Sample API from Permit Scouter — 1 operation(s) for sample.
  name: Permit Scouter Sample API
  slug: permitscouter-com-sample-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/permitscouter-com/capabilities/permitscouter-com-capability-edges.yml
  title: Permit Scouter Business Capability Map
  type: CapabilityMap
  url: capabilities/permitscouter-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/permitscouter-com/agentic-access/permitscouter-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/permitscouter-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/permitscouter-com/plans/permitscouter-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/permitscouter-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/permitscouter-com/rules/permitscouter-com-rules.yml
  title: ''
  type: Spectral
  url: rules/permitscouter-com-rules.yml
- group: design
  href: https://artifacts.apis.io/permitscouter-com/json-ld/permitscouter-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/permitscouter-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/permitscouter-com/vocabulary/permitscouter-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/permitscouter-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/permitscouter-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/permitscouter-com/data-model/permitscouter-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/permitscouter-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/permitscouter-com/errors/permitscouter-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/permitscouter-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/permitscouter-com/conformance/permitscouter-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/permitscouter-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/permitscouter-com/well-known/permitscouter-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/permitscouter-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/permitscouter-com/hosts/permitscouter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/permitscouter-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/permitscouter-com/security/permitscouter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/permitscouter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://permitscouter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://permitscouter.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.permitscouter.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://permitscouter.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://permitscouter.com/privacy
created: '2026-11-20'
description: Permit Scouter provides real-time building permit data for businesses across Tampa Bay, Southwest and Central Florida. It aggregates new permits the morning after they are filed, offering details such as job value, trade, contractor, and dates. The service is API‑first, with pay‑per‑call pricing in USDC on Base, no subscription required, and includes weekly reports and coverage of multiple trades like roofing, HVAC, solar, and remodel.
jsonld:
- class_count: 2
  name: Permitscouter Com Context
  property_count: 6
  slug: permitscouter-com-context
layout: provider
modified: '2026-11-20'
name: Permit Scouter
nav: Providers
network: true
overview: 'Permit Scouter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Contractors API, Coverage API, Health API, and 4 more. Tagged areas include Company, Real-Time Data, Building Permits, and USDC Payments.


  The Permit Scouter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Permit Scouter''s developer surface includes documentation, API reference, and 16 more developer resources.'
plans:
- name: Permit Scouter Plans Pricing
  plan_count: 2
  slug: permitscouter-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Permit Scouter API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: permitscouter-com-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 19.5
      score: 12.0
      weight: 0.15
    base: 33.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.95
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.8
    catalog_earned_first_party: 8.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 58.7
    developer_ergonomics: 18.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Permit Scouter Domain Security
  slug: permitscouter-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: permits-search
  slug: permitscouter-com-permits-search
  url: https://artifacts.apis.io/permitscouter-com/skills/permitscouter-com-permits-search.md
slug: permitscouter-com
tags:
- Company
- Real-Time Data
- Building Permits
- USDC Payments
website: https://permitscouter.com/
---
