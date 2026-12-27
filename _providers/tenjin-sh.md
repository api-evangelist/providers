---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Tenjin Agentic Access
  operation_count: 6
  slug: tenjin-sh-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://tenjin.sh
  baseurl_source: declared
  description: The Docs Lookup API from Tenjin — 1 operation(s) for docs lookup.
  name: Tenjin Docs Lookup API
  slug: tenjin-sh-docs-lookup-api
- baseURL: https://tenjin.sh
  baseurl_source: declared
  description: The Feedback API from Tenjin — 1 operation(s) for feedback.
  name: Tenjin Feedback API
  slug: tenjin-sh-feedback-api
- baseURL: https://tenjin.sh
  baseurl_source: declared
  description: The Health API from Tenjin — 1 operation(s) for health.
  name: Tenjin Health API
  slug: tenjin-sh-health-api
- baseURL: https://tenjin.sh
  baseurl_source: declared
  description: The Phone Lookup API from Tenjin — 1 operation(s) for phone lookup.
  name: Tenjin Phone Lookup API
  slug: tenjin-sh-phone-lookup-api
- baseURL: https://tenjin.sh
  baseurl_source: declared
  description: The X402 Router API from Tenjin — 2 operation(s) for x402 router.
  name: Tenjin X402 Router API
  slug: tenjin-sh-x402-router-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/tenjin-sh/capabilities/tenjin-sh-capability-edges.yml
  title: Tenjin Business Capability Map
  type: CapabilityMap
  url: capabilities/tenjin-sh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tenjin-sh/agentic-access/tenjin-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tenjin-sh-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tenjin-sh/rules/tenjin-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/tenjin-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/tenjin-sh/json-ld/tenjin-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tenjin-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/tenjin-sh/vocabulary/tenjin-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tenjin-sh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tenjin-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tenjin-sh/data-model/tenjin-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tenjin-sh-data-model.yml
- group: design
  href: https://artifacts.apis.io/tenjin-sh/errors/tenjin-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tenjin-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tenjin-sh/conformance/tenjin-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tenjin-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tenjin-sh/llms/tenjin-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tenjin-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/tenjin-sh/well-known/tenjin-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tenjin-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/tenjin-sh/hosts/tenjin-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tenjin-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/tenjin-sh/vendors/tenjin-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tenjin-sh-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://tenjin.sh/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/tenjin-sh/security/tenjin-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenjin-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tenjin.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://tenjin.sh/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tenjin.sh/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tenjin.sh/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BackTrackCo/tenjin-agent
created: '2026-11-26'
description: Tenjin provides a tool router for coding agents, allowing AI assistants to access a curated set of external tools without needing API keys or manual MCP setup. It offers pay‑per‑use pricing for actions like generating audio, fetching data, or creating images, with costs as low as a few cents per call. The platform integrates with popular AI models such as Claude and Codex, and includes a marketplace of tools like ElevenLabs, CoinMarketCap, and Wolfram Alpha. Tenjin aims to simplify tool usage for agents, handling installation, budgeting, and routing automatically.
image: https://tenjin.sh/opengraph-image?66c185237c4fe0a5
json_schemas:
- name: PhoneLookupResult
  property_count: 11
  slug: tenjin-sh-phone-lookup-result
- name: RouterHookResponse
  property_count: 6
  slug: tenjin-sh-router-hook-response
- name: RouterIdentitiesResponse
  property_count: 9
  slug: tenjin-sh-router-identities-response
- name: RouterLookupResponse
  property_count: 7
  slug: tenjin-sh-router-lookup-response
- name: RouterPaidRequest
  property_count: 0
  slug: tenjin-sh-router-paid-request
- name: RouterRequest
  property_count: 0
  slug: tenjin-sh-router-request
jsonld:
- class_count: 11
  name: Tenjin Sh Context
  property_count: 37
  slug: tenjin-sh-context
layout: provider
modified: '2026-11-26'
name: Tenjin
nav: Providers
network: true
overview: 'Tenjin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Docs Lookup API, Feedback API, Health API, and 2 more. Tagged areas include Artificial Intelligence, Tool Router, Pay-per-use, Automation, and Coding Agents.


  The Tenjin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tenjin''s developer surface includes API reference, documentation, and 18 more developer resources.'
plans:
- name: Tenjin Plans Pricing
  plan_count: 2
  slug: tenjin-sh-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Tenjin API Rules
  rule_count: 50
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 3
  slug: tenjin-sh-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.01
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 31.9
    discoverability: 83.9
    operational_transparency: 4.8
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Tenjin Domain Security
  slug: tenjin-sh-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tenjin-sh
tags:
- Artificial Intelligence
- Tool Router
- Pay-per-use
- Automation
- Coding Agents
website: https://tenjin.sh/
---
