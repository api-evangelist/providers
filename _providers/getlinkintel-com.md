---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 50.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP server providing evidence for AI assistants from a user's X posts.
  name: LinkIntel API
  slug: linkintel-api
- baseURL: https://www.getlinkintel.com
  baseurl_source: declared
  description: 'LinkIntel is an MCP server that gives an AI assistant evidence for its next social post: the customer''s own recent X posts once they connect X, X''s ranking weights and optional public X posts they cho'
  name: LinkIntel API API
  slug: linkintel-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/getlinkintel-com/rules/getlinkintel-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getlinkintel-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getlinkintel-com/json-ld/getlinkintel-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getlinkintel-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getlinkintel-com/vocabulary/getlinkintel-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getlinkintel-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getlinkintel-com/conformance/getlinkintel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getlinkintel-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/getlinkintel-com/plans/getlinkintel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getlinkintel-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getlinkintel-com/data-model/getlinkintel-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getlinkintel-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/getlinkintel-com/authentication/getlinkintel-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getlinkintel-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getlinkintel-com/errors/getlinkintel-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getlinkintel-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/getlinkintel-com/llms/getlinkintel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getlinkintel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getlinkintel-com/well-known/getlinkintel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getlinkintel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getlinkintel-com/hosts/getlinkintel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getlinkintel-com-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.getlinkintel.com/integrations/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getlinkintel.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getlinkintel.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.getlinkintel.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getlinkintel.com/pricing.md
- group: docs
  title: ''
  type: APIReference
  url: https://www.getlinkintel.com/docs/mcp
- group: auth
  href: https://artifacts.apis.io/getlinkintel-com/security/getlinkintel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getlinkintel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getlinkintel.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getlinkintel.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.getlinkintel.com/.well-known/agent-skills/index.json
created: '2026-11-09'
description: LinkIntel provides an MCP server that supplies AI assistants with a user's X post results and ranking weights, enabling AI‑generated content to cite the user's own metrics. Built by Marcos Placona in the UK, the service aggregates X post data, ranking code, and daily updates, offering a privacy‑first, no‑publishing approach for AI‑assisted drafting.
image: https://www.getlinkintel.com/opengraph-image?bccd546898a538d7
json_schemas:
- name: IngestRequest
  property_count: 0
  slug: getlinkintel-com-ingest-request
- name: IngestResult
  property_count: 5
  slug: getlinkintel-com-ingest-result
- name: JsonRpcRequest
  property_count: 4
  slug: getlinkintel-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: getlinkintel-com-json-rpc-response
jsonld:
- class_count: 6
  name: Getlinkintel Com Context
  property_count: 15
  slug: getlinkintel-com-context
layout: provider
modified: '2026-11-09'
name: LinkIntel
nav: Providers
network: true
overview: 'LinkIntel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Artificial Intelligence, MCP, Content, and Analytics.


  The LinkIntel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LinkIntel''s developer surface includes authentication, engineering blog, pricing, API reference, and 17 more developer resources.'
plans:
- name: LinkIntel Plans Pricing
  plan_count: 1
  slug: getlinkintel-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: LinkIntel API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 1
  slug: getlinkintel-com-rules
score:
  band: developing
  composite: 42.1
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
    base: 42.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.05
  coverage:
    artifact_dirs: 20
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 66.0
    developer_ergonomics: 27.2
    discoverability: 83.9
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
  provenance:
    conformance: derived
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
screenshot: https://apis.io/screenshots/getlinkintel-com/getlinkintel-com-2026-12-08T212118.png
security:
- kind: authentication
  name: LinkIntel Authentication
  slug: getlinkintel-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LinkIntel Domain Security
  slug: getlinkintel-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getlinkintel-com
tags:
- Company
- Artificial Intelligence
- MCP
- Content
- Analytics
website: https://getlinkintel.com/
---
