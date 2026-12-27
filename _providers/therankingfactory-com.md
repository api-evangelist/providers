---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: therankingfactory-com Agentic Access
  operation_count: 1
  slug: therankingfactory-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://therankingfactory.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Public API from therankingfactory-com — 1 operation(s) for public.
  name: therankingfactory-com Public API
  phrasing_intents:
  - id: checkSite
    intent: Check a site for AI search readiness
    question: Is this site crawlable by AI search engines?
  phrasing_ops: 1
  slug: therankingfactory-com-public-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/therankingfactory-com/capabilities/therankingfactory-com-capability-edges.yml
  title: therankingfactory-com Business Capability Map
  type: CapabilityMap
  url: capabilities/therankingfactory-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/therankingfactory-com/agentic-access/therankingfactory-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/therankingfactory-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/therankingfactory-com/plans/therankingfactory-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/therankingfactory-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/therankingfactory-com/rules/therankingfactory-com-rules.yml
  title: ''
  type: Spectral
  url: rules/therankingfactory-com-rules.yml
- group: design
  href: https://artifacts.apis.io/therankingfactory-com/json-ld/therankingfactory-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/therankingfactory-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/therankingfactory-com/vocabulary/therankingfactory-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/therankingfactory-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/therankingfactory-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/therankingfactory-com/data-model/therankingfactory-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/therankingfactory-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/therankingfactory-com/authentication/therankingfactory-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/therankingfactory-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/therankingfactory-com/scopes/therankingfactory-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/therankingfactory-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/therankingfactory-com/errors/therankingfactory-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/therankingfactory-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/therankingfactory-com/conformance/therankingfactory-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/therankingfactory-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/therankingfactory-com/llms/therankingfactory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/therankingfactory-com-llms.txt
- group: build
  href: https://artifacts.apis.io/therankingfactory-com/mcp/therankingfactory-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/therankingfactory-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/therankingfactory-com/mcp/therankingfactory-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/therankingfactory-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/therankingfactory-com/well-known/therankingfactory-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/therankingfactory-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/therankingfactory-com/hosts/therankingfactory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/therankingfactory-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/therankingfactory-com/vendors/therankingfactory-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/therankingfactory-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://therankingfactory.com/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://therankingfactory.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://therankingfactory.com/privacy
- group: start
  title: ''
  type: Login
  url: https://therankingfactory.com/login
- group: auth
  href: https://artifacts.apis.io/therankingfactory-com/security/therankingfactory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/therankingfactory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://therankingfactory.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://therankingfactory.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://therankingfactory.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://therankingfactory.com/openapi/site-check.json
- group: start
  title: ''
  type: GettingStarted
  url: https://therankingfactory.com/start-trial
- group: operate
  title: ''
  type: Support
  url: https://therankingfactory.com/contact
- group: company
  title: ''
  type: Blog
  url: https://therankingfactory.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://therankingfactory.com/pricing
- group: commercial
  href: https://artifacts.apis.io/therankingfactory-com/terms/therankingfactory-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/therankingfactory-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/therankingfactory-com/privacy/therankingfactory-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/therankingfactory-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/therankingfactory-com/eligibility/therankingfactory-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/therankingfactory-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/therankingfactory-com/ai-preferences/therankingfactory-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/therankingfactory-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/therankingfactory-com/data-license/therankingfactory-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/therankingfactory-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://therankingfactory.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://therankingfactory.com/openapi.json
  - status: 401
    url: https://therankingfactory.com/api/mcp
  - status: 200
    url: https://therankingfactory.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: The Ranking Factory provides an AI‑powered SEO platform that helps businesses improve their visibility in both traditional search results and emerging AI answer engines. By analyzing gaps where AI assistants like ChatGPT, Gemini, and Perplexity do not cite a company, the service automatically generates missing content from the business’s own material, publishes it, and re‑measures impact. Features include a free site‑check REST API, read/write MCP servers for deeper integration, and tools for answer‑engine optimization (AEO) and generative engine optimization (GEO). The platform supports multiple AI models, offers tiered pricing, and integrates with popular CMSs.
finops:
- has_sources: true
  method: derived
  name: therankingfactory-com Finops
  primary_unit: subscription
  service_category: ''
  slug: therankingfactory-com-finops
  template: false
image: https://therankingfactory.com/logo-full.png
json_schemas:
- name: SiteCheckResult
  property_count: 7
  slug: therankingfactory-com-site-check-result
jsonld:
- class_count: 5
  name: Therankingfactory Com Context
  property_count: 19
  slug: therankingfactory-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at therankingfactory.com.
  name: therankingfactory-com MCP Server
  slug: therankingfactory-com-mcp-yml
modified: '2026-10-30'
name: therankingfactory-com
nav: Providers
network: true
overview: 'therankingfactory-com publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Artificial Intelligence, SEO, Marketing, Analytics, and Automation.


  The therankingfactory-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  therankingfactory-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: therankingfactory-com Plans Pricing
  plan_count: 4
  slug: therankingfactory-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: therankingfactory-com Rate Limits
  slug: therankingfactory-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: therankingfactory-com API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: therankingfactory-com-rules
scopes:
- name: therankingfactory-com Scopes
  scope_count: 6
  slug: therankingfactory-com-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 58.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.11
  coverage:
    artifact_dirs: 42
    catalog_earned: 74.2
    catalog_earned_first_party: 12.0
    catalog_gap: 40.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 62.1
    discoverability: 85.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/therankingfactory-com/therankingfactory-com-2026-11-03T144632.png
security:
- kind: authentication
  name: therankingfactory-com Authentication
  slug: therankingfactory-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: therankingfactory-com Domain Security
  slug: therankingfactory-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: site-check
  slug: therankingfactory-com-site-check-skill
  url: https://artifacts.apis.io/therankingfactory-com/skills/therankingfactory-com-site-check-skill.md
slug: therankingfactory-com
tags:
- Artificial Intelligence
- SEO
- Marketing
- Analytics
- Automation
website: https://therankingfactory.com/
---
