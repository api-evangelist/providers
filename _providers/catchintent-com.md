---
access_model:
  confidence: high
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: CatchIntent Agentic Access
  operation_count: 11
  slug: catchintent-com-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- description: Public discovery metadata for CatchIntent – the intent layer for B2B outbound.
  name: CatchIntent API
  slug: catchintent-api
- baseURL: https://engine.catchintent.com
  baseurl_source: declared
  description: Agent-readable discovery resources served from the marketing origin.
  name: CatchIntent Discovery API
  slug: catchintent-com-discovery-api
- baseURL: https://engine.catchintent.com
  baseurl_source: declared
  conformant_ops: 1
  description: Service health checks.
  name: CatchIntent Health API
  slug: catchintent-com-health-api
- baseURL: https://engine.catchintent.com
  baseurl_source: declared
  description: Model Context Protocol endpoint and related discovery metadata.
  name: CatchIntent MCP API
  slug: catchintent-com-mcp-api
- baseURL: https://engine.catchintent.com
  baseurl_source: declared
  conformant_ops: 4
  description: OAuth 2.1 discovery for MCP authentication.
  name: CatchIntent OAuth API
  slug: catchintent-com-oauth-api
artifact_total: 37
common:
- group: other
  href: https://artifacts.apis.io/catchintent-com/capabilities/catchintent-com-capability-edges.yml
  title: CatchIntent Business Capability Map
  type: CapabilityMap
  url: capabilities/catchintent-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/catchintent-com/agentic-access/catchintent-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/catchintent-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/catchintent-com/plans/catchintent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/catchintent-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/catchintent-com/rules/catchintent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/catchintent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/catchintent-com/json-ld/catchintent-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/catchintent-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/catchintent-com/vocabulary/catchintent-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/catchintent-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/catchintent-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/catchintent-com/data-model/catchintent-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/catchintent-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/catchintent-com/errors/catchintent-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/catchintent-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/catchintent-com/conformance/catchintent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/catchintent-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/catchintent-com/llms/catchintent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/catchintent-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/catchintent-com/well-known/catchintent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/catchintent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/catchintent-com/hosts/catchintent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/catchintent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/catchintent-com/vendors/catchintent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/catchintent-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://catchintent.com/terms-of-service/
- group: start
  title: ''
  type: SignUp
  url: https://app.catchintent.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://catchintent.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CatchIntent
- group: operate
  title: ''
  type: ChangeLog
  url: https://catchintent.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://catchintent.com/docs/quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://catchintent.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/catchintent-com/scopes/catchintent-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/catchintent-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/catchintent-com/authentication/catchintent-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/catchintent-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/catchintent-com/security/catchintent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catchintent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://catchintent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://catchintent.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://catchintent.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://catchintent.com/blog/
- group: start
  title: ''
  type: Demo
  url: https://catchintent.com/demo/
- group: commercial
  href: https://artifacts.apis.io/catchintent-com/terms/catchintent-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/catchintent-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/catchintent-com/privacy/catchintent-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/catchintent-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/catchintent-com/eligibility/catchintent-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/catchintent-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/catchintent-com/ai-preferences/catchintent-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/catchintent-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/catchintent-com/data-license/catchintent-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/catchintent-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/catchintent/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://catchintent.com/.well-known/agent-skills/index.json
created: '2026-11-04'
description: CatchIntent finds B2B buyers showing real intent, ranks them, and drafts the opener. You get a daily queue of warm leads, ready to send or push to your CRM. The platform offers AI scoring, multi‑product workspaces, and integrations with major CRMs and outreach tools, targeting outbound sales teams and agencies.
examples:
- key_count: 3
  name: CatchIntent Mcp Tools List
  slug: catchintent-com-mcp-tools-list
finops:
- has_sources: true
  method: derived
  name: CatchIntent Finops
  primary_unit: subscription
  service_category: ''
  slug: catchintent-com-finops
  template: false
image: https://catchintent.com/og/index.png
json_schemas:
- name: AgentSkillsIndex
  property_count: 2
  slug: catchintent-com-agent-skills-index
- name: ApiCatalog
  property_count: 1
  slug: catchintent-com-api-catalog
- name: JsonRpcResponse
  property_count: 4
  slug: catchintent-com-json-rpc-response
- name: lead_enrich
  property_count: 1
  slug: catchintent-com-lead-enrich-input
- name: lead_get
  property_count: 1
  slug: catchintent-com-lead-get-input
- name: lead_push_to_crm
  property_count: 2
  slug: catchintent-com-lead-push-to-crm-input
- name: lead_regenerate_sequence
  property_count: 2
  slug: catchintent-com-lead-regenerate-sequence-input
- name: lead_search
  property_count: 7
  slug: catchintent-com-lead-search-input
- name: lead_update_sequence
  property_count: 2
  slug: catchintent-com-lead-update-sequence-input
- name: lead_update_status
  property_count: 2
  slug: catchintent-com-lead-update-status-input
- name: McpServerCard
  property_count: 6
  slug: catchintent-com-mcp-server-card
- name: OAuthAuthorizationServerMetadata
  property_count: 11
  slug: catchintent-com-oauth-authorization-server-metadata
- name: OAuthProtectedResourceMetadata
  property_count: 3
  slug: catchintent-com-oauth-protected-resource-metadata
- name: product_create
  property_count: 8
  slug: catchintent-com-product-create-input
- name: product_delete
  property_count: 1
  slug: catchintent-com-product-delete-input
- name: product_get
  property_count: 1
  slug: catchintent-com-product-get-input
- name: product_list
  property_count: 0
  slug: catchintent-com-product-list-input
- name: product_update
  property_count: 9
  slug: catchintent-com-product-update-input
- name: workspace_icp_options
  property_count: 1
  slug: catchintent-com-workspace-icp-options-input
- name: workspace_usage
  property_count: 0
  slug: catchintent-com-workspace-usage-input
jsonld:
- class_count: 9
  name: Catchintent Com Context
  property_count: 26
  slug: catchintent-com-context
layout: provider
modified: '2026-11-04'
name: CatchIntent
nav: Providers
network: true
overview: 'CatchIntent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Discovery API, Health API, MCP API, and 2 more. Tagged areas include B2B, Sales, Intent Data, Artificial Intelligence, and Outbound.


  The CatchIntent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CatchIntent''s developer surface includes signup flow, changelog, getting-started guide, API reference, authentication, documentation, pricing, and 29 more developer resources.'
plans:
- name: CatchIntent Plans Pricing
  plan_count: 1
  slug: catchintent-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 7
  name: CatchIntent Rate Limits
  slug: catchintent-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: CatchIntent API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 3
  slug: catchintent-com-rules
scopes:
- name: CatchIntent Scopes
  scope_count: 9
  slug: catchintent-com-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.33
  coverage:
    artifact_dirs: 43
    catalog_earned: 76.8
    catalog_earned_first_party: 20.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 59.2
    developer_ergonomics: 48.1
    discoverability: 83.9
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CatchIntent Authentication
  slug: catchintent-com-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: CatchIntent Domain Security
  slug: catchintent-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: catchintent-check-health-and-catalog
  slug: catchintent-com-check-health-and-catalog
  url: https://artifacts.apis.io/catchintent-com/skills/catchintent-com-check-health-and-catalog.md
- name: catchintent-connect-mcp
  slug: catchintent-com-connect-mcp
  url: https://artifacts.apis.io/catchintent-com/skills/catchintent-com-connect-mcp.md
slug: catchintent-com
tags:
- B2B
- Sales
- Intent Data
- Artificial Intelligence
- Outbound
website: https://catchintent.com/
---
