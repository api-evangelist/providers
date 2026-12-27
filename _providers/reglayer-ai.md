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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: RegLayer Agentic Access
  operation_count: 9
  slug: reglayer-ai-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- baseURL: https://reglayer.com
  baseurl_source: declared
  description: The Agent API from RegLayer — 9 operation(s) for agent.
  name: RegLayer Agent API
  slug: reglayer-ai-agent-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/reglayer-ai/agentic-access/reglayer-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reglayer-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/reglayer-ai/rules/reglayer-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/reglayer-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/reglayer-ai/json-ld/reglayer-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reglayer-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/reglayer-ai/vocabulary/reglayer-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reglayer-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reglayer-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reglayer-ai/data-model/reglayer-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reglayer-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/reglayer-ai/conventions/reglayer-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reglayer-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/reglayer-ai/conventions/reglayer-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reglayer-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/reglayer-ai/errors/reglayer-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reglayer-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reglayer-ai/conformance/reglayer-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reglayer-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reglayer-ai/llms/reglayer-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reglayer-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/reglayer-ai/well-known/reglayer-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reglayer-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/reglayer-ai/hosts/reglayer-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reglayer-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/reglayer-ai/vendors/reglayer-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reglayer-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://reglayer.com/security
- group: auth
  href: https://artifacts.apis.io/reglayer-ai/authentication/reglayer-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reglayer-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reglayer-ai/security/reglayer-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reglayer-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reglayer.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reglayer.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reglayer.com/terms
created: '2026-11-22'
description: RegLayer provides AI‑native regulatory intelligence for technology companies, offering data‑center siting insights, fintech and healthcare compliance analysis, and custom regulatory solutions. Their platform combines automated monitoring of public records with expert legal judgment to help businesses navigate complex, multi‑jurisdictional regulations efficiently.
image: https://reglayer.com/assets/homepage/social-preview.png
json_schemas:
- name: CheckPurchaseRequest
  property_count: 7
  slug: reglayer-ai-check-purchase-request
- name: Order
  property_count: 19
  slug: reglayer-ai-order
- name: Product
  property_count: 9
  slug: reglayer-ai-product
- name: PurchaseRequest
  property_count: 10
  slug: reglayer-ai-purchase-request
jsonld:
- class_count: 4
  name: Reglayer Ai Context
  property_count: 36
  slug: reglayer-ai-context
layout: provider
modified: '2026-11-22'
name: RegLayer
nav: Providers
network: true
overview: 'RegLayer publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Data, Artificial Intelligence, Regulatory, Compliance, and Data Center.


  The RegLayer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RegLayer''s developer surface includes authentication and 19 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: RegLayer API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: reglayer-ai-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.09
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 61.6
    developer_ergonomics: 13.4
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RegLayer Authentication
  slug: reglayer-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: RegLayer Domain Security
  slug: reglayer-ai-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: reglayer-ai-purchase-instant-brief
  slug: reglayer-ai-purchase-instant-brief
  url: https://artifacts.apis.io/reglayer-ai/skills/reglayer-ai-purchase-instant-brief.md
slug: reglayer-ai
tags:
- Data
- Artificial Intelligence
- Regulatory
- Compliance
- Data Center
website: https://reglayer.com/
---
