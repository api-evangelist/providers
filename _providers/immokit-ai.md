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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: immokit-ai Agentic Access
  operation_count: 3
  slug: immokit-ai-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.immokit.ai
  baseurl_source: declared
  description: The Bodenrichtwert API from immokit-ai — 1 operation(s) for bodenrichtwert.
  name: immokit-ai Bodenrichtwert API
  slug: immokit-ai-bodenrichtwert-api
- baseURL: https://api.immokit.ai
  baseurl_source: declared
  description: The Bodenwert API from immokit-ai — 1 operation(s) for bodenwert.
  name: immokit-ai Bodenwert API
  slug: immokit-ai-bodenwert-api
- baseURL: https://api.immokit.ai
  baseurl_source: declared
  description: The Me API from immokit-ai — 1 operation(s) for me.
  name: immokit-ai Me API
  slug: immokit-ai-me-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/immokit-ai/capabilities/immokit-ai-capability-edges.yml
  title: immokit-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/immokit-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/immokit-ai/agentic-access/immokit-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/immokit-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/immokit-ai/rules/immokit-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/immokit-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/immokit-ai/json-ld/immokit-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/immokit-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/immokit-ai/vocabulary/immokit-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/immokit-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/immokit-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/immokit-ai/data-model/immokit-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/immokit-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/immokit-ai/errors/immokit-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/immokit-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/immokit-ai/conformance/immokit-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/immokit-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/immokit-ai/well-known/immokit-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/immokit-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/immokit-ai/hosts/immokit-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/immokit-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/immokit-ai/vendors/immokit-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/immokit-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://immokit.ai/legal/en/privacy-policy
- group: auth
  href: https://artifacts.apis.io/immokit-ai/authentication/immokit-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/immokit-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/immokit-ai/security/immokit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immokit-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://immokit.ai/
created: '2026-11-12'
description: 'immokit-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://immokit.ai/og-image.png
json_schemas:
- name: BodenrichtwertResponse
  property_count: 9
  slug: immokit-ai-bodenrichtwert-response
- name: BodenwertResponse
  property_count: 18
  slug: immokit-ai-bodenwert-response
jsonld:
- class_count: 6
  name: Immokit Ai Context
  property_count: 53
  slug: immokit-ai-context
layout: provider
modified: '2026-11-12'
name: immokit-ai
nav: Providers
network: true
overview: 'immokit-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Bodenrichtwert API, Bodenwert API, and Me API. Tagged areas include Company.


  The immokit-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  immokit-ai''s developer surface includes authentication and 15 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: immokit-ai API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: immokit-ai-rules
scopes:
- name: immokit-ai Scopes
  scope_count: 0
  slug: immokit-ai-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.82
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.2
    catalog_earned_first_party: 0.0
    catalog_gap: 65.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 13.4
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/immokit-ai/immokit-ai-2026-12-08T220144.png
security:
- kind: authentication
  name: immokit-ai Authentication
  slug: immokit-ai-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: immokit-ai Domain Security
  slug: immokit-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: immokit-ai-calculate-land-value
  slug: immokit-ai-calculate-land-value
  url: https://artifacts.apis.io/immokit-ai/skills/immokit-ai-calculate-land-value.md
slug: immokit-ai
tags:
- Company
website: https://immokit.ai/
---
