---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Combined Agentic Access
  operation_count: 1
  slug: trycombined-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Permissioned Source catalogue, read-only SQL, grants, and content-free operational activity.
  name: Context OS API
  slug: context-os-api
- baseURL: https://platform.trycombined.com
  baseurl_source: declared
  description: The Accounts API from Combined — 1 operation(s) for accounts.
  name: Combined Accounts API
  slug: trycombined-com-accounts-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/trycombined-com/agentic-access/trycombined-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trycombined-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trycombined-com/plans/trycombined-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trycombined-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trycombined-com/rules/trycombined-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trycombined-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trycombined-com/json-ld/trycombined-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trycombined-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trycombined-com/vocabulary/trycombined-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trycombined-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trycombined-com/data-model/trycombined-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trycombined-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/trycombined-com/conventions/trycombined-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trycombined-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/trycombined-com/conventions/trycombined-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trycombined-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trycombined-com/authentication/trycombined-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trycombined-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/trycombined-com/errors/trycombined-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trycombined-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trycombined-com/conformance/trycombined-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trycombined-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trycombined-com/llms/trycombined-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trycombined-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trycombined-com/well-known/trycombined-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trycombined-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trycombined-com/hosts/trycombined-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trycombined-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trycombined-com/vendors/trycombined-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trycombined-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trycombined.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.trycombined.com/connectors/category/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trycombined.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trycombined.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.trycombined.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.trycombined.com/docs/getting-started/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://www.trycombined.com/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/trycombined-com/security/trycombined-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trycombined-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trycombined.com/
created: '2026-11-27'
description: 'trycombined-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.trycombined.com/images/og/fde.png
jsonld:
- class_count: 1
  name: Trycombined Com Context
  property_count: 1
  slug: trycombined-com-context
layout: provider
modified: '2026-11-27'
name: Combined
nav: Providers
network: true
overview: 'Combined publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Accounts API, and 1 more. Tagged areas include Data, Artificial Intelligence, Platform, Managed, and Business.


  The Combined catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Combined''s developer surface includes authentication, support, pricing, documentation, getting-started guide, API reference, and 18 more developer resources.'
plans:
- name: Combined Plans Pricing
  plan_count: 1
  slug: trycombined-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Combined API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: trycombined-com-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 41.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.52
  coverage:
    artifact_dirs: 20
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Combined Authentication
  slug: trycombined-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Combined Domain Security
  slug: trycombined-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: trycombined-com
tags:
- Data
- Artificial Intelligence
- Platform
- Managed
- Business
website: https://trycombined.com/
---
