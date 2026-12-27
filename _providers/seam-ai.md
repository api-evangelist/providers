---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - https://www.getseam.ai/pricing
  - https://www.getseam.ai/get-started
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 31.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://enricher.getseam.ai
  baseurl_source: declared
  description: The Completions API from Seam AI — 1 operation(s) for completions.
  name: Seam AI Completions API
  phrasing_intents:
  - id: completions_request_v1_chat_completions_post
    intent: Get a streamed chat completion
    question: How do I get a model to answer a prompt and stream the tokens as they come out?
  phrasing_ops: 1
  slug: seam-ai-completions-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/seam-ai/overlays/seam-ai-enrichment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/seam-ai-enrichment-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.getseam.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getseam.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getseam.ai/onboarding/getting-started/overview
- group: company
  title: ''
  type: Blog
  url: https://www.getseam.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getseam.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.getseam.ai/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getseam.ai/legal/master-services-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getseam.ai/legal/privacy
- group: agent
  href: https://artifacts.apis.io/seam-ai/llms/seam-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seam-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/seam-ai/mcp/seam-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/seam-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/seam-ai/mcp/seam-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/seam-ai-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/seam-ai/a2a/seam-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/seam-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/seam-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/seam-ai/well-known/seam-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seam-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/seam-ai/authentication/seam-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seam-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/seam-ai/conventions/seam-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seam-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/seam-ai/errors/seam-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seam-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/seam-ai/data-model/seam-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seam-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/seam-ai/lifecycle/seam-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/seam-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/seam-ai/conformance/seam-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seam-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/seam-ai/conformance/seam-ai-conformance.yml
  title: ''
  type: Compliance
  url: conformance/seam-ai-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/seam-ai/plans/seam-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seam-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/seam-ai/rate-limits/seam-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/seam-ai-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/seam-ai/security/seam-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seam-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/seam-ai/terms/seam-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seam-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seam-ai/privacy/seam-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seam-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seam-ai/eligibility/seam-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seam-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/seam-ai/ai-preferences/seam-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/seam-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/seam-ai/data-license/seam-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seam-ai-data-license.yml
created: '2026-07-17'
description: Seam AI (legal entity Talkmore Inc.) is an AI-native account-based marketing (ABM) platform that uses AI agents to score accounts against an ICP, monitor first- and third-party buying signals, prospect and enrich contacts, and execute multi-channel outbound plays into Salesforce, HubSpot, Outreach, Salesloft, Marketo, LinkedIn Ads and the customer data warehouse. Backed by Bessemer Venture Partners, the company has been acquired and is merging its product into Clarify as "Clarify Signals"; the getseam.ai marketing site now serves an acquisition notice. The developer surface remains live at docs.getseam.ai, which publishes an OpenAPI 3.1.0 contract for the Seam AI Enrichment API, an llms.txt index, an anonymous Model Context Protocol server, an A2A agent card, and a provider-authored Agent Skill. The API host named in that spec (enricher.getseam.ai) no longer resolves in DNS.
finops:
- has_sources: true
  method: derived
  name: Seam AI Finops
  primary_unit: subscription
  service_category: ''
  slug: seam-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seam-ai.png
layout: provider
mcp_servers:
- description: 'Seam AI runs a remote, anonymous Model Context Protocol server on its documentation host. It is a documentation-search server (the Mintlify docs MCP surface), not a server over the Seam product API: t'
  name: Seam AI
  slug: seam-ai
modified: '2026-08-13'
name: Seam AI
nav: Providers
network: true
overview: 'Seam AI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Completions API. Tagged areas include Company, Artificial Intelligence, Account Based Marketing, Sales Intelligence, and Marketing.


  The Seam AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Seam AI''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, authentication, and 24 more developer resources.'
plans:
- name: Seam AI Plans Pricing
  plan_count: 3
  slug: seam-ai-plans-pricing
- name: Seam AI Price Estimates
  plan_count: 0
  slug: seam-ai-price-estimates
random_paper: 29
rate_limits:
- limit_count: 0
  name: Seam AI Rate Limits
  slug: seam-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Seam AI API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: seam-ai-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.02
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 63.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 45.0
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/seam-ai/seam-ai-2026-08-17T081740.png
security:
- kind: authentication
  name: Seam AI Authentication
  slug: seam-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Seam AI Domain Security
  slug: seam-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Signal
  slug: seam-ai-signal
  url: https://artifacts.apis.io/seam-ai/skills/seam-ai-signal.md
slug: seam-ai
tags:
- Company
- Artificial Intelligence
- Account Based Marketing
- Sales Intelligence
- Marketing
- AI Agents
- CRM
- Data Enrichment
- Intent Data
- Sales Automation
- A2A
website: https://www.getseam.ai/
---
