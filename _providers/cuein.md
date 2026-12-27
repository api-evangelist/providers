---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Cuein Agentic Access
  operation_count: 5
  slug: cuein-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.cuein.ai/answers/v1
  baseurl_source: declared
  description: APIs for getting answers
  name: Cuein Answers API
  slug: cuein-answers-api
- baseURL: https://api.cuein.ai/insights/v1
  baseurl_source: declared
  description: APIs for retrieving customer-support interaction insights
  name: Cuein Conversations API
  slug: cuein-conversations-api
artifact_total: 13
collections:
- collection_type: open
  name: Cuein answers API
  slug: open-cuein-answers-api
- collection_type: open
  name: Cuein answers conversations API
  slug: open-cuein-conversations-api
common:
- group: company
  title: ''
  type: Website
  url: https://cuein.ai/
- group: other
  href: https://artifacts.apis.io/cuein/capabilities/cuein-capability-edges.yml
  title: Cuein Business Capability Map
  type: CapabilityMap
  url: capabilities/cuein-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cuein/overlays/cuein-answers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cuein-answers-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/cuein/security/cuein-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuein-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cuein/agentic-access/cuein-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cuein-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cuein/authentication/cuein-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cuein-authentication.yml
- group: agent
  href: https://artifacts.apis.io/cuein/llms/cuein-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cuein-llms.txt
- group: agent
  href: https://artifacts.apis.io/cuein/mcp/cuein-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cuein-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cuein/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cuein/conventions/cuein-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cuein-conventions.yml
- group: design
  href: https://artifacts.apis.io/cuein/errors/cuein-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cuein-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cuein/data-model/cuein-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cuein-data-model.yml
- group: design
  href: https://artifacts.apis.io/cuein/conformance/cuein-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cuein-conformance.yml
- group: design
  href: https://artifacts.apis.io/cuein/lifecycle/cuein-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cuein-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/cuein/security/cuein-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cuein-trust-center.yml
- group: other
  href: https://artifacts.apis.io/cuein/overlays/cuein-insights-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cuein-insights-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cuein/well-known/cuein-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cuein-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://developer.cuein.ai/.well-known/api-catalog
- group: build
  href: https://artifacts.apis.io/cuein/packages/cuein-packages.yml
  title: ''
  type: Packages
  url: packages/cuein-packages.yml
- group: commercial
  href: https://artifacts.apis.io/cuein/plans/cuein-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cuein-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cuein/rate-limits/cuein-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cuein-rate-limits.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cuein.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://cuein-api.readme.io/reference
- group: docs
  title: ''
  type: APIReference
  url: https://cuein-api.readme.io/reference
- group: company
  title: ''
  type: Blog
  url: https://cuein.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://cuein.ai/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cuein
- group: operate
  title: ''
  type: Support
  url: mailto:support@cuein.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cuein.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cuein.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/cuein/terms/cuein-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cuein-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cuein/privacy/cuein-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cuein-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cuein/compliance/cuein-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cuein-compliance.yml
- group: other
  href: https://artifacts.apis.io/cuein/eligibility/cuein-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cuein-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cuein/ai-preferences/cuein-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cuein-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cuein/data-license/cuein-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cuein-data-license.yml
created: '2026-07-17'
description: 'Cuein is an AI-native customer-experience platform ("co-pilot for customer experience teams") that unifies structured and unstructured customer-support data and applies generative AI to surface contact reasons, root causes, resolutions, and metrics such as Inferred CSAT and Resolution Rate. Its public developer surface exposes two REST APIs: an Insights API for retrieving per-conversation and bulk conversation insights over a date range, and an Answers API that generates answers grounded in a tenant''s knowledge articles and documents. Both APIs use x-api-key authentication and are documented on a ReadMe-hosted developer hub. Cuein was acquired by ServiceNow (announced Q1 2025); the standalone developer hub remains live. Backed by Lightspeed Venture Partners.'
image: https://files.readme.io/083b62d-Logo.svg
layout: provider
modified: '2026-08-14'
name: Cuein
nav: Providers
network: true
overview: 'Cuein publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Answers API and Conversations API. Tagged areas include Company, Customer Experience, Customer Service, Conversation Intelligence, and Generative AI.


  The Cuein catalog on APIs.io includes 1 Spectral governance ruleset.


  Cuein''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 31 more developer resources.'
plans:
- name: Cuein Plans Pricing
  plan_count: 0
  slug: cuein-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Cuein Rate Limits
  slug: cuein-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Cuein API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 6
    warn: 1
  slug: cuein-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 17.9
      score: 21.7
      weight: 0.15
    base: 38.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.96
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 48.2
    developer_ergonomics: 33.1
    discoverability: 83.9
    operational_transparency: 4.8
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 50.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cuein/cuein-2026-07-25T210908.png
security:
- kind: authentication
  name: Cuein Authentication
  slug: cuein-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cuein Domain Security
  slug: cuein-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cuein Trust Center
  slug: cuein-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: Retrieve customer conversation insights
  slug: cuein-conversation-insights
  url: https://artifacts.apis.io/cuein/skills/cuein-conversation-insights.md
- name: Answer a question from the knowledge base
  slug: cuein-knowledge-answer
  url: https://artifacts.apis.io/cuein/skills/cuein-knowledge-answer.md
slug: cuein
tags:
- Company
- Customer Experience
- Customer Service
- Conversation Intelligence
- Generative AI
- Insights
- Knowledge Base
- Contact Center
website: https://cuein.ai/
---
