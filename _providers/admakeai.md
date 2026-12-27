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
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AdMakeAI Agentic Access
  operation_count: 65
  slug: admakeai-agentic-access
  summary_line: 65 operations
api_count: 1
apis:
- baseURL: https://admakeai.com/api/v1
  baseurl_source: declared
  description: RPC-style JSON REST API with dot-named tRPC procedure paths (e.g. adGeneration.create) covering ad image and UGC video generation, batch ad sets, ad copy, competitor ad research, Meta analytics, and M
  name: AdMakeAI REST API
  slug: admakeai-rest-api
- description: Hosted, stateless streamable-HTTP MCP server exposing tools across account, projects, uploads, ad image generation, ad copy, ad sets, UGC video, competitor research, Meta publishing and Meta analytics
  name: AdMakeAI MCP Server
  slug: admakeai-mcp-server
- description: 'Published SKILL.md that teaches an agent tool selection from natural-language intent, credit mechanics, pagination, destructive-action confirmation, and prompt patterns for ad creative. Installed via '
  name: AdMakeAI Agent Skill
  slug: admakeai-agent-skill
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/admakeai/finops/admakeai-finops.yml
  title: ''
  type: FinOps
  url: finops/admakeai-finops.yml
- group: design
  href: https://artifacts.apis.io/admakeai/rules/admakeai-rules.yml
  title: ''
  type: Spectral
  url: rules/admakeai-rules.yml
- group: design
  href: https://artifacts.apis.io/admakeai/json-ld/admakeai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/admakeai-context.jsonld
- group: design
  href: https://artifacts.apis.io/admakeai/vocabulary/admakeai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/admakeai-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/admakeai/lifecycle/admakeai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/admakeai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/admakeai/errors/admakeai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/admakeai-problem-types.yml
- group: other
  href: https://artifacts.apis.io/admakeai/hosts/admakeai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/admakeai-hosts.yml
- group: build
  href: https://artifacts.apis.io/admakeai/integrations/admakeai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/admakeai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/admakeai/vendors/admakeai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/admakeai-vendors.yml
- group: build
  href: https://artifacts.apis.io/admakeai/packages/admakeai-packages.yml
  title: ''
  type: SDKs
  url: packages/admakeai-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.admakeai.com/press
- group: company
  title: ''
  type: Website
  url: https://www.admakeai.com/
- group: commercial
  title: MIT
  type: License
  url: https://github.com/mesmerlord/admakeai-agent-skills/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/admakeai/well-known/admakeai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/admakeai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/admakeai/llms/admakeai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/admakeai-llms.txt
- group: build
  href: https://artifacts.apis.io/admakeai/packages/admakeai-packages.yml
  title: ''
  type: Packages
  url: packages/admakeai-packages.yml
- group: auth
  href: https://artifacts.apis.io/admakeai/authentication/admakeai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/admakeai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/admakeai/scopes/admakeai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/admakeai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/admakeai/agentic-access/admakeai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/admakeai-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/admakeai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/admakeai/conventions/admakeai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/admakeai-conventions.yml
- group: design
  href: https://artifacts.apis.io/admakeai/errors/admakeai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/admakeai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/admakeai/conformance/admakeai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/admakeai-conformance.yml
- group: design
  href: https://artifacts.apis.io/admakeai/lifecycle/admakeai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/admakeai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/admakeai/data-model/admakeai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/admakeai-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/admakeai/plans/admakeai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/admakeai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/admakeai/rate-limits/admakeai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/admakeai-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/admakeai/security/admakeai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/admakeai-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://admakeai.com/agents
- group: docs
  title: ''
  type: Documentation
  url: https://admakeai.com/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://admakeai.com/api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://admakeai.com/connect
- group: operate
  title: ''
  type: Support
  url: https://admakeai.com/resources/faq
- group: company
  title: ''
  type: Blog
  url: https://admakeai.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://admakeai.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://admakeai.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://admakeai.com/resources/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://admakeai.com/resources/privacy-policy
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/mesmerlord/admakeai-mcp
- group: commercial
  href: https://artifacts.apis.io/admakeai/terms/admakeai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/admakeai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/admakeai/privacy/admakeai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/admakeai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/admakeai/eligibility/admakeai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/admakeai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/admakeai/ai-preferences/admakeai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/admakeai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/admakeai/data-license/admakeai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/admakeai-data-license.yml
created: '2026-08-11'
description: AI ad-creative platform for Meta, Instagram, and TikTok that turns product photos or prompts into finished ad images and UGC-style video ads, batch-generates ad-set variations, generates ad copy, researches competitor ads from the Meta Ad Library, reads Meta campaign analytics, and drafts and publishes campaigns through the official Meta Marketing API. It publishes an OpenAPI 3.1 contract at /openapi.json for its agent tools, served two ways, as a hosted streamable-HTTP MCP server at /api/mcp and as 1:1 REST endpoints at /api/v1, both bound to one account and one credit pool. It implements the full MCP authorization stack (RFC 8414, RFC 9728, RFC 7591, PKCE S256) with three scopes filtered at tools/list, publishes an llms.txt, an MCP server card and an agent-skills index under /.well-known/, and ships a first-party Agent Skill for coding agents.
finops:
- has_sources: true
  method: derived
  name: AdMakeAI Finops
  primary_unit: 200 credits
  service_category: ''
  slug: admakeai-finops
  template: false
image: https://admakeai.com/apple-touch-icon.png
jsonld:
- class_count: 3
  name: Admakeai Context
  property_count: 4
  slug: admakeai-context
layout: provider
mcp_servers:
- description: ''
  name: AdMakeAI MCP Server
  slug: mcp
modified: '2026-12-03'
name: AdMakeAI
nav: Providers
network: true
overview: 'AdMakeAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including REST API, and 2 more. Tagged areas include Advertising, Marketing, AdTech, Generative AI, and Image Generation.


  The AdMakeAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AdMakeAI''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: AdMakeAI Plans Pricing
  plan_count: 8
  slug: admakeai-plans-pricing
- name: AdMakeAI Price Estimates
  plan_count: 0
  slug: admakeai-price-estimates
random_paper: 13
rate_limits:
- limit_count: 2
  name: AdMakeAI Rate Limits
  slug: admakeai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: AdMakeAI API Rules
  rule_count: 66
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 3
  slug: admakeai-rules
scopes:
- name: AdMakeAI Scopes
  scope_count: 4
  slug: admakeai-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 17.9
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.98
  coverage:
    artifact_dirs: 37
    catalog_earned: 70.8
    catalog_earned_first_party: 20.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 71.1
    developer_ergonomics: 69.8
    discoverability: 76.7
    operational_transparency: 31.0
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/admakeai/admakeai-2026-09-02T144111.png
security:
- kind: authentication
  name: AdMakeAI Authentication
  slug: admakeai-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: AdMakeAI Domain Security
  slug: admakeai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: admakeai-api
  slug: admakeai-api
  url: https://artifacts.apis.io/admakeai/skills/admakeai-api.md
slug: admakeai
tags:
- Advertising
- Marketing
- AdTech
- Generative AI
- Image Generation
- Video Generation
- Meta Ads
- Competitive Intelligence
- MCP
- Agents
- Agent Skills
website: https://www.admakeai.com/
---
