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
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Blend Agentic Access
  operation_count: 2
  slug: blend-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://docs.byblend.com/api-reference
  baseurl_source: declared
  description: Blend API provides endpoints for pharmacy integration.
  name: Blend API
  slug: blend-api
artifact_total: 8
asyncapis:
- description: ''
  name: Blend Webhooks
  slug: blend-webhooks
common:
- group: design
  href: https://artifacts.apis.io/blend/vocabulary/blend-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blend-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/blend/data-model/blend-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blend-data-model.yml
- group: agent
  href: https://artifacts.apis.io/blend/agentic-access/blend-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blend-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/blend/rules/blend-rules.yml
  title: ''
  type: Spectral
  url: rules/blend-rules.yml
- group: design
  href: https://artifacts.apis.io/blend/asyncapi/blend-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/blend-webhooks.yml
- group: design
  href: https://artifacts.apis.io/blend/conventions/blend-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blend-conventions.yml
- group: auth
  href: https://artifacts.apis.io/blend/authentication/blend-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blend-authentication.yml
- group: design
  href: https://artifacts.apis.io/blend/errors/blend-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blend-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blend/conformance/blend-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blend-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blend/llms/blend-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blend-llms.txt
- group: other
  href: https://artifacts.apis.io/blend/a2a/blend-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/blend-a2a.yml
- group: agent
  href: https://artifacts.apis.io/blend/well-known/blend-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blend-well-known.yml
- group: other
  href: https://artifacts.apis.io/blend/hosts/blend-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blend-hosts.yml
- group: other
  href: https://artifacts.apis.io/blend/vendors/blend-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blend-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.byblend.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://byblend.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.byblend.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.byblend.com\
- group: docs
  title: ''
  type: APIReference
  url: https://byblend.com/developers
- group: auth
  href: https://artifacts.apis.io/blend/security/blend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blend-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://byblend.com/
created: '2026-12-10'
description: Blend is a modern compounding pharmacy offering medication fulfillment services. By Blend LLC operates a state‑licensed 503A compounding pharmacy, providing patient‑specific prescriptions in branded packaging to improve compliance and treatment speed. The company emphasizes fast turnaround, extended expiration dates, and a technology platform that streamlines fulfillment for providers and patients. Blend’s API enables integration with healthcare systems to automate ordering, tracking, and inventory management, supporting a seamless pharmacy experience.
image: https://byblend.com/images/card-image.png
json_schemas:
- name: NewPlant
  property_count: 0
  slug: blend-new-plant
- name: Plant
  property_count: 0
  slug: blend-plant
layout: provider
modified: '2026-12-10'
name: Blend
nav: Providers
network: true
overview: 'Blend is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmacy, Healthcare, and Compounding.


  The Blend catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Blend''s developer surface includes authentication, documentation, API reference, and 18 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Blend API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: blend-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.77
  coverage:
    artifact_dirs: 21
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.7
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Blend Authentication
  slug: blend-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Blend Domain Security
  slug: blend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blend
tags:
- Company
- Pharmacy
- Healthcare
- Compounding
website: https://byblend.com/
---
