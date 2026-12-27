---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 24.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Auth API from scanbimlabs-io, for auth.
  name: scanbimlabs-io Auth API
  slug: scanbimlabs-io-auth-api
- description: The Cde API from scanbimlabs-io, for cde.
  name: scanbimlabs-io Cde API
  slug: scanbimlabs-io-cde-api
- description: The Keys API from scanbimlabs-io, for keys.
  name: scanbimlabs-io Keys API
  slug: scanbimlabs-io-keys-api
- description: The Morpheon API from scanbimlabs-io, for morpheon.
  name: scanbimlabs-io Morpheon API
  slug: scanbimlabs-io-morpheon-api
- description: The Zapier API from scanbimlabs-io, for zapier.
  name: scanbimlabs-io Zapier API
  slug: scanbimlabs-io-zapier-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/scanbimlabs-io/mcp/scanbimlabs-io-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/scanbimlabs-io-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/scanbimlabs-io/hosts/scanbimlabs-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scanbimlabs-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/scanbimlabs-io/vendors/scanbimlabs-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scanbimlabs-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scanbimlabs-io/security/scanbimlabs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scanbimlabs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scanbimlabs.io/
created: '2026-10-29'
description: 'scanbimlabs-io is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: GetApiMorpheonPersonasResponse
  property_count: 1
  slug: scanbimlabs-io-get-api-morpheon-personas-response
- name: GetApiZapierTriggersUploadsResponse
  property_count: 8
  slug: scanbimlabs-io-get-api-zapier-triggers-uploads-response
- name: PostApiAuthLoginRequest
  property_count: 2
  slug: scanbimlabs-io-post-api-auth-login-request
- name: PostApiMorpheonChatRequest
  property_count: 2
  slug: scanbimlabs-io-post-api-morpheon-chat-request
- name: PostApiMorpheonChatResponse
  property_count: 3
  slug: scanbimlabs-io-post-api-morpheon-chat-response
- name: PostApiMorpheonMemoryRememberRequest
  property_count: 2
  slug: scanbimlabs-io-post-api-morpheon-memory-remember-request
jsonld:
- class_count: 11
  name: Scanbimlabs Io Context
  property_count: 20
  slug: scanbimlabs-io-context
layout: provider
modified: '2026-10-29'
name: scanbimlabs-io
nav: Providers
network: true
overview: 'scanbimlabs-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth API, Cde API, Keys API, and 2 more. Tagged areas include Company.


  The scanbimlabs-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: scanbimlabs-io Plans Pricing
  plan_count: 3
  slug: scanbimlabs-io-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: scanbimlabs-io API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: scanbimlabs-io-rules
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 14.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.08
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.5
    catalog_earned_first_party: 12.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 17.6
    developer_ergonomics: 0.0
    discoverability: 31.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 6
      marker_coverage: 85.7
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scanbimlabs-io/scanbimlabs-io-2026-11-03T142751.png
security:
- kind: authentication
  name: scanbimlabs-io Authentication
  slug: scanbimlabs-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: scanbimlabs-io Domain Security
  slug: scanbimlabs-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: scanbimlabs-io
tags:
- Company
website: https://scanbimlabs.io/
---
