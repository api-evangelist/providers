---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Syl Guardian Agentic Access
  operation_count: 5
  slug: sylai-io-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://guardian.sylai.io
  baseurl_source: declared
  description: The guardrail API from Syl Guardian, for guardrail.
  name: Syl Guardian Guardrail API
  slug: sylai-io-guardrail-api
- baseURL: https://guardian.sylai.io
  baseurl_source: declared
  description: The ops API from Syl Guardian, for ops.
  name: Syl Guardian Ops API
  slug: sylai-io-ops-api
- baseURL: https://guardian.sylai.io
  baseurl_source: declared
  description: The uploads API from Syl Guardian, for uploads.
  name: Syl Guardian Uploads API
  slug: sylai-io-uploads-api
artifact_total: 17
common:
- group: design
  href: https://artifacts.apis.io/sylai-io/conventions/sylai-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sylai-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/sylai-io/agentic-access/sylai-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sylai-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sylai-io/rate-limits/sylai-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sylai-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sylai-io/plans/sylai-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sylai-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sylai-io/rules/sylai-io-rules.yml
  title: ''
  type: Spectral
  url: rules/sylai-io-rules.yml
- group: design
  href: https://artifacts.apis.io/sylai-io/json-ld/sylai-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sylai-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/sylai-io/vocabulary/sylai-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sylai-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sylai-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sylai-io/data-model/sylai-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sylai-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sylai-io/changelog/sylai-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sylai-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/sylai-io/conventions/sylai-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sylai-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/sylai-io/lifecycle/sylai-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sylai-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sylai-io/errors/sylai-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sylai-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sylai-io/errors/sylai-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sylai-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sylai-io/conformance/sylai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sylai-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/sylai-io/overlays/sylai-io-guardian-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sylai-io-guardian-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sylai-io/llms/sylai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sylai-io-llms.txt
- group: build
  href: https://artifacts.apis.io/sylai-io/mcp/sylai-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sylai-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sylai-io/mcp/sylai-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sylai-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/sylai-io/hosts/sylai-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sylai-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/sylai-io/integrations/sylai-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sylai-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sylai-io/vendors/sylai-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sylai-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/sylai-io/packages/sylai-io-packages.yml
  title: ''
  type: SDKs
  url: packages/sylai-io-packages.yml
- group: build
  href: https://artifacts.apis.io/sylai-io/packages/sylai-io-packages.yml
  title: ''
  type: Packages
  url: packages/sylai-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/sylai-io/authentication/sylai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sylai-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sylai-io/security/sylai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sylai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sylai.io/
- group: docs
  title: ''
  type: Documentation
  url: https://sylai.io/guardian/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://sylai.io/guardian/docs
- group: docs
  title: ''
  type: APIReference
  url: https://guardian.sylai.io/docs
- group: operate
  title: ''
  type: Support
  url: https://forum.sylai.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://sylai.io/changelog
created: '2026-12-24'
description: Syl Guardian, from Syl AI LLC (sylai.io), is a causal guardrail for AI agents. Before an agent acts on a claim, such as raising an ad budget because ROAS looks strong, it sends the claim and its dataset to Guardian over a REST API or an MCP server. Guardian checks whether the claimed effect still holds after adjusting for confounders and returns a pass, caution or hold verdict with the adjusted effect. The numbers are computed deterministically, not by an LLM. Guardian started with ad-spend and bidding decisions on Meta and Google, and Syl also makes Syl Pulse (email-driven causal analytics for leaders) and Syl Analyze (a desktop causal inference app for analysts).
image: https://sylai.io/favicon.png
json_schemas:
- name: DatasetInfo
  property_count: 6
  slug: sylai-io-dataset-info
- name: ReviewRequest
  property_count: 17
  slug: sylai-io-review-request
- name: ReviewResponse
  property_count: 27
  slug: sylai-io-review-response
- name: UploadRequestResponse
  property_count: 5
  slug: sylai-io-upload-request-response
jsonld:
- class_count: 16
  name: Sylai Io Context
  property_count: 73
  slug: sylai-io-context
layout: provider
mcp_servers:
- description: Hosted streamable-HTTP MCP server for Syl Guardian, the causal guardrail for AI agents. Documented in https://sylai.io/llms.txt and https://sylai.io/guardian/docs; registry name io.sylai/guardian (pub
  name: Syl Guardian MCP Server
  slug: syl-guardian-mcp-server
modified: '2026-12-24'
name: Syl Guardian
nav: Providers
network: true
overview: 'Syl Guardian publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Guardrail API, Ops API, and Uploads API. Tagged areas include Company, Causal Inference, AI Agents, Guardrails, and MCP.


  The Syl Guardian catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Syl Guardian''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, support, and 26 more developer resources.'
plans:
- name: Syl Guardian Plans Pricing
  plan_count: 2
  slug: sylai-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Syl Guardian Rate Limits
  slug: sylai-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Syl Guardian API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 6
    warn: 1
  slug: sylai-io-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.57
  coverage:
    artifact_dirs: 27
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Syl Guardian Authentication
  slug: sylai-io-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Syl Guardian Domain Security
  slug: sylai-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: review-a-causal-claim
  slug: sylai-io-review-a-causal-claim
  url: https://artifacts.apis.io/sylai-io/skills/sylai-io-review-a-causal-claim.md
- name: review-a-large-dataset
  slug: sylai-io-review-a-large-dataset
  url: https://artifacts.apis.io/sylai-io/skills/sylai-io-review-a-large-dataset.md
slug: sylai-io
tags:
- Company
- Causal Inference
- AI Agents
- Guardrails
- MCP
- Advertising
- Analytics
website: https://sylai.io/
---
