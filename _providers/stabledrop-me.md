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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Stabledrop Agentic Access
  operation_count: 13
  slug: stabledrop-me-agentic-access
  summary_line: 13 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.stabledrop.me/api/ap2
  baseurl_source: declared
  description: The Authorization API from Stabledrop — 1 operation(s) for authorization.
  name: Stabledrop Authorization API
  slug: stabledrop-me-authorization-api
- baseURL: https://api.stabledrop.me/api/ap2
  baseurl_source: declared
  description: The Escrow API from Stabledrop — 1 operation(s) for escrow.
  name: Stabledrop Escrow API
  slug: stabledrop-me-escrow-api
- baseURL: https://api.stabledrop.me/api/ap2
  baseurl_source: declared
  description: The Health API from Stabledrop — 1 operation(s) for health.
  name: Stabledrop Health API
  slug: stabledrop-me-health-api
- baseURL: https://api.stabledrop.me/api/ap2
  baseurl_source: declared
  description: The Parties API from Stabledrop — 2 operation(s) for parties.
  name: Stabledrop Parties API
  slug: stabledrop-me-parties-api
- baseURL: https://api.stabledrop.me/api/ap2
  baseurl_source: declared
  description: The Prepare API from Stabledrop — 1 operation(s) for prepare.
  name: Stabledrop Prepare API
  slug: stabledrop-me-prepare-api
- baseURL: https://api.stabledrop.me/api/ap2
  baseurl_source: declared
  description: The Request API from Stabledrop — 2 operation(s) for request.
  name: Stabledrop Request API
  slug: stabledrop-me-request-api
- baseURL: https://api.stabledrop.me/api/ap2
  baseurl_source: declared
  description: The Requests API from Stabledrop — 1 operation(s) for requests.
  name: Stabledrop Requests API
  slug: stabledrop-me-requests-api
- baseURL: https://api.stabledrop.me/api/ap2
  baseurl_source: declared
  description: The Reserve API from Stabledrop — 1 operation(s) for reserve.
  name: Stabledrop Reserve API
  slug: stabledrop-me-reserve-api
- baseURL: https://api.stabledrop.me/api/ap2
  baseurl_source: declared
  description: The Settle API from Stabledrop — 1 operation(s) for settle.
  name: Stabledrop Settle API
  slug: stabledrop-me-settle-api
- baseURL: https://api.stabledrop.me/api/ap2
  baseurl_source: declared
  description: The .well Known API from Stabledrop — 2 operation(s) for .well known.
  name: Stabledrop .well Known API
  slug: stabledrop-me-well-known-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/stabledrop-me/capabilities/stabledrop-me-capability-edges.yml
  title: Stabledrop Business Capability Map
  type: CapabilityMap
  url: capabilities/stabledrop-me-capability-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://stabledrop.me/landing_simple/help/
- group: agent
  href: https://artifacts.apis.io/stabledrop-me/agentic-access/stabledrop-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stabledrop-me-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/stabledrop-me/rules/stabledrop-me-rules.yml
  title: ''
  type: Spectral
  url: rules/stabledrop-me-rules.yml
- group: design
  href: https://artifacts.apis.io/stabledrop-me/json-ld/stabledrop-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stabledrop-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/stabledrop-me/vocabulary/stabledrop-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stabledrop-me-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stabledrop-me/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stabledrop-me/data-model/stabledrop-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stabledrop-me-data-model.yml
- group: design
  href: https://artifacts.apis.io/stabledrop-me/errors/stabledrop-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stabledrop-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stabledrop-me/conformance/stabledrop-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stabledrop-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stabledrop-me/llms/stabledrop-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stabledrop-me-llms.txt
- group: other
  href: https://artifacts.apis.io/stabledrop-me/hosts/stabledrop-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stabledrop-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/stabledrop-me/vendors/stabledrop-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stabledrop-me-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stabledrop-me/authentication/stabledrop-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stabledrop-me-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stabledrop-me/security/stabledrop-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stabledrop-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stabledrop.me/
- group: docs
  title: ''
  type: APIReference
  url: https://api.stabledrop.me/api/ap2/settle/doc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stabledrop.me/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stabledrop.me/privacy-policy/
created: '2026-11-25'
description: Stabledrop provides protected payment services that enable businesses and individuals to send and receive money with a built‑in escrow‑like safeguard. Operating under Conduit‑UCPI Ltd in Scotland, the platform charges a flat 1% fee and offers AI‑assisted payment approvals, customizable checkout flows, and instant fund releases. It aims to reduce fraud risk while simplifying cross‑border transactions for merchants, freelancers, and partners.
image: https://stabledrop.me/preview.png
json_schemas:
- name: AuthorizationBody
  property_count: 5
  slug: stabledrop-me-authorization-body
- name: EscrowAddressBody
  property_count: 8
  slug: stabledrop-me-escrow-address-body
- name: PrepareBody
  property_count: 11
  slug: stabledrop-me-prepare-body
- name: RequestBody
  property_count: 8
  slug: stabledrop-me-request-body
- name: SettleBody
  property_count: 15
  slug: stabledrop-me-settle-body
- name: SettleResponse
  property_count: 3
  slug: stabledrop-me-settle-response
jsonld:
- class_count: 19
  name: Stabledrop Me Context
  property_count: 52
  slug: stabledrop-me-context
layout: provider
modified: '2026-11-25'
name: Stabledrop
nav: Providers
network: true
overview: 'Stabledrop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authorization API, Escrow API, Health API, and 7 more. Tagged areas include Company, Payments, Fintech, and Escrow.


  The Stabledrop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stabledrop''s developer surface includes support, authentication, API reference, and 16 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Stabledrop API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: stabledrop-me-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.44
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.3
    developer_ergonomics: 20.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Stabledrop Authentication
  slug: stabledrop-me-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Stabledrop Domain Security
  slug: stabledrop-me-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: stabledrop-me-create-and-fund-request
  slug: stabledrop-me-create-and-fund-request
  url: https://artifacts.apis.io/stabledrop-me/skills/stabledrop-me-create-and-fund-request.md
slug: stabledrop-me
tags:
- Company
- Payments
- Fintech
- Escrow
website: https://stabledrop.me/
---
