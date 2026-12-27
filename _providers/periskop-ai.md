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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Periskop Agentic Access
  operation_count: 1
  slug: periskop-ai-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://mcp.periskop.ai
  baseurl_source: declared
  description: Run a shopping discovery and receive structured product results.
  name: Periskop Shopping Discovery API
  slug: periskop-ai-shopping-discovery-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/periskop-ai/capabilities/periskop-ai-capability-edges.yml
  title: Periskop Business Capability Map
  type: CapabilityMap
  url: capabilities/periskop-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/periskop-ai/agentic-access/periskop-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/periskop-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/periskop-ai/plans/periskop-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/periskop-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/periskop-ai/rules/periskop-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/periskop-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/periskop-ai/json-ld/periskop-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/periskop-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/periskop-ai/vocabulary/periskop-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/periskop-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/periskop-ai/data-model/periskop-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/periskop-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/periskop-ai/errors/periskop-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/periskop-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/periskop-ai/conformance/periskop-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/periskop-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/periskop-ai/llms/periskop-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/periskop-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/periskop-ai/well-known/periskop-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/periskop-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/periskop-ai/hosts/periskop-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/periskop-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://periskop.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://periskop.ai/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://periskop.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://periskop.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://periskop.ai/developer/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://periskop.ai/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://periskop.ai/developer/docs?step=quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://periskop.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/periskop-ai/authentication/periskop-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/periskop-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/periskop-ai/security/periskop-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/periskop-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://periskop.ai/
created: '2026-11-20'
description: Periskop provides product discovery for AI agents, offering a single MCP/API call that returns in‑stock products with live prices, merchant links, and structured responses. It enables developers to build shopping assistants, commerce copilots, and procurement workflows without crawling individual sites, delivering reliable, hallucination‑free results for AI‑driven applications.
image: https://periskop.ai/og.png
json_schemas:
- name: DiscoveryRequest
  property_count: 11
  slug: periskop-ai-discovery-request
- name: DiscoveryResponse
  property_count: 21
  slug: periskop-ai-discovery-response
jsonld:
- class_count: 8
  name: Periskop Ai Context
  property_count: 70
  slug: periskop-ai-context
layout: provider
modified: '2026-11-20'
name: Periskop
nav: Providers
network: true
overview: 'Periskop publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Shopping Discovery API. Tagged areas include Artificial Intelligence, Product Discovery, Shopping, Agents, and Commerce.


  The Periskop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Periskop''s developer surface includes pricing, documentation, getting-started guide, API reference, authentication, and 18 more developer resources.'
plans:
- name: Periskop Plans Pricing
  plan_count: 3
  slug: periskop-ai-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Periskop API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: periskop-ai-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.61
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Periskop Authentication
  slug: periskop-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Periskop Domain Security
  slug: periskop-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: periskop-ai
tags:
- Artificial Intelligence
- Product Discovery
- Shopping
- Agents
- Commerce
website: https://periskop.ai/
---
