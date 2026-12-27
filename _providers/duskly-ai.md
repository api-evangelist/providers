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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: duskly-ai Agentic Access
  operation_count: 3
  slug: duskly-ai-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://duskly.ai
  baseurl_source: declared
  description: The Health API from duskly-ai — 1 operation(s) for health.
  name: duskly-ai Health API
  slug: duskly-ai-health-api
- baseURL: https://duskly.ai
  baseurl_source: declared
  description: The Verify API from duskly-ai — 2 operation(s) for verify.
  name: duskly-ai Verify API
  slug: duskly-ai-verify-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/duskly-ai/agentic-access/duskly-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/duskly-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/duskly-ai/plans/duskly-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/duskly-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/duskly-ai/rules/duskly-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/duskly-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/duskly-ai/json-ld/duskly-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/duskly-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/duskly-ai/vocabulary/duskly-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/duskly-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/duskly-ai/data-model/duskly-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/duskly-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/duskly-ai/errors/duskly-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/duskly-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/duskly-ai/conformance/duskly-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/duskly-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/duskly-ai/llms/duskly-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duskly-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/duskly-ai/mcp/duskly-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/duskly-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/duskly-ai/well-known/duskly-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/duskly-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/duskly-ai/hosts/duskly-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/duskly-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/duskly-ai/vendors/duskly-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/duskly-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://duskly.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://duskly.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://duskly.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://duskly.ai/guides
- group: docs
  title: ''
  type: APIReference
  url: https://duskly.ai/developers
- group: auth
  href: https://artifacts.apis.io/duskly-ai/security/duskly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duskly-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://duskly.ai/
created: '2026-11-06'
description: Duskly provides AI-powered virtual staging and photo editing tools for real‑estate listings. It offers services such as virtual furniture placement, decluttering, sky replacement, day‑to‑dusk conversion, and virtual renovation, delivering edited images with original photos, disclosure wording, and audit records to meet MLS compliance requirements. Pricing is per photo ($5), per listing ($29), or via subscription plans for agents and studios.
finops:
- has_sources: true
  method: derived
  name: duskly-ai Finops
  primary_unit: ''
  service_category: ''
  slug: duskly-ai-finops
  template: true
image: https://duskly.ai/og-image.jpg
json_schemas:
- name: Health
  property_count: 3
  slug: duskly-ai-health
- name: VerificationReport
  property_count: 4
  slug: duskly-ai-verification-report
jsonld:
- class_count: 3
  name: Duskly Ai Context
  property_count: 10
  slug: duskly-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at duskly.ai.
  name: duskly-ai MCP Server
  slug: duskly-ai-mcp-yml
modified: '2026-11-06'
name: duskly-ai
nav: Providers
network: true
overview: 'duskly-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Health API and Verify API. Tagged areas include Virtual Staging, AI Photo Editing, Real Estate, MLS Compliance, and Real Estate Tools.


  The duskly-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  duskly-ai''s developer surface includes pricing, documentation, API reference, and 17 more developer resources.'
plans:
- name: duskly-ai Plans Pricing
  plan_count: 5
  slug: duskly-ai-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: duskly-ai API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: duskly-ai-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.09
  coverage:
    artifact_dirs: 25
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 16.3
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: duskly-ai Domain Security
  slug: duskly-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: duskly-ai
tags:
- Virtual Staging
- AI Photo Editing
- Real Estate
- MLS Compliance
- Real Estate Tools
website: https://duskly.ai/
---
