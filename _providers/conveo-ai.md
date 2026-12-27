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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Conveo Agentic Access
  operation_count: 4
  slug: conveo-ai-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that lets an AI assistant configure and analyse Conveo studies, authenticated with OAuth or an organization API key for read-only tools; anonymous tools/list return
  name: Conveo MCP Server
  slug: conveo-mcp-server
- baseURL: https://app.conveo.ai/public-api/v1
  baseurl_source: declared
  description: The Interviews API from Conveo — 1 operation(s) for interviews.
  name: Conveo Interviews API
  slug: conveo-ai-interviews-api
- baseURL: https://app.conveo.ai/public-api/v1
  baseurl_source: declared
  description: The Studies API from Conveo — 3 operation(s) for studies.
  name: Conveo Studies API
  slug: conveo-ai-studies-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/conveo-ai/capabilities/conveo-ai-capability-edges.yml
  title: Conveo Business Capability Map
  type: CapabilityMap
  url: capabilities/conveo-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/conveo-ai/agentic-access/conveo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/conveo-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/conveo-ai/plans/conveo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conveo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/conveo-ai/rules/conveo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/conveo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/conveo-ai/json-ld/conveo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/conveo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/conveo-ai/vocabulary/conveo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/conveo-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/conveo-ai/data-model/conveo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/conveo-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/conveo-ai/changelog/conveo-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/conveo-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/conveo-ai/conventions/conveo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/conveo-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/conveo-ai/lifecycle/conveo-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/conveo-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/conveo-ai/lifecycle/conveo-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/conveo-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/conveo-ai/errors/conveo-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/conveo-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/conveo-ai/errors/conveo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/conveo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/conveo-ai/conformance/conveo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conveo-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/conveo-ai/overlays/conveo-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/conveo-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/conveo-ai/llms/conveo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conveo-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/conveo-ai/mcp/conveo-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/conveo-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/conveo-ai/mcp/conveo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/conveo-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/conveo-ai/well-known/conveo-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/conveo-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/conveo-ai/well-known/conveo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/conveo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/conveo-ai/hosts/conveo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conveo-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/conveo-ai/integrations/conveo-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/conveo-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/conveo-ai/vendors/conveo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conveo-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/conveo-ai/authentication/conveo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/conveo-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/conveo-ai/security/conveo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conveo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conveo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://conveo.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://conveo.ai/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://conveo.ai/docs/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://conveo.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://conveo.ai/foundations/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.conveo.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.conveo.ai/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conveo.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conveo.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.conveo.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.conveo.ai/
- group: company
  title: ''
  type: Blog
  url: https://conveo.ai/insights
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/conveo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/conveo-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/ConveoAI
- group: agent
  title: ''
  type: LLMSTxt
  url: https://conveo.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/conveo-ai/terms/conveo-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conveo-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conveo-ai/privacy/conveo-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conveo-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conveo-ai/compliance/conveo-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/conveo-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/conveo-ai/eligibility/conveo-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conveo-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/conveo-ai/ai-preferences/conveo-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/conveo-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/conveo-ai/data-license/conveo-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conveo-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/conveo/claude-plugin
created: '2026-11-04'
description: Conveo is an AI-led qualitative research platform (Y Combinator-backed) whose AI moderator runs interviews with real people at scale and analyses the conversations into decision-ready evidence for research, insights and marketing teams, cutting time-to-insight from weeks to days. Interviews compound into a queryable understanding layer. Conveo publishes product documentation, an API reference and a remote MCP server at https://app.conveo.ai/api/mcp (Streamable HTTP; OAuth, or an organization API key for read-only tools), plus a trust center and status page.
image: https://conveo.ai/assets/files/1OR19A0R4lHQiBWenbunX0Sid4.jpg
json_schemas:
- name: Interview
  property_count: 7
  slug: conveo-ai-interview
- name: PaginatedResponse
  property_count: 2
  slug: conveo-ai-paginated-response
- name: SingleStudyResponse
  property_count: 4
  slug: conveo-ai-single-study-response
- name: Study
  property_count: 5
  slug: conveo-ai-study
jsonld:
- class_count: 5
  name: Conveo Ai Context
  property_count: 13
  slug: conveo-ai-context
layout: provider
mcp_servers:
- description: 'Conveo''s official remote MCP server lets AI assistants read research and perform authorized study-design and analysis actions. OAuth exposes the full tool set (subject to user permissions and feature '
  name: Conveo MCP Server
  slug: conveo-mcp-server
modified: '2026-11-04'
name: Conveo
nav: Providers
network: true
overview: 'Conveo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Interviews API, Studies API, and 1 more. Tagged areas include Company, Artificial Intelligence, Qualitative Research, Market Research, and Customer Interviews.


  The Conveo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Conveo''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 42 more developer resources.'
plans:
- name: Conveo Plans Pricing
  plan_count: 7
  slug: conveo-ai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Conveo Rate Limits
  slug: conveo-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Conveo API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: conveo-ai-rules
score:
  band: strong
  composite: 65.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 63.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.29
  coverage:
    artifact_dirs: 36
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 48.1
    discoverability: 85.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.3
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
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Conveo Authentication
  slug: conveo-ai-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Conveo Domain Security
  slug: conveo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: conveo-ai
tags:
- Company
- Artificial Intelligence
- Qualitative Research
- Market Research
- Customer Interviews
- Consumer Insights
- MCP
website: https://conveo.ai/
---
