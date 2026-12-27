---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The publisher ingest API for the Gist Content Network. Publisher partners push articles to ProRata in real time (POST /ingest/article) or in bulk for archived content (POST /ingest/multiple_articles),
  name: Gist Content API (Ingest)
  slug: prorataai-gist-content-api
- baseURL: https://api.gist.ai
  baseurl_source: declared
  description: The Chat API from ProRata.ai — 5 operation(s) for chat.
  name: ProRata.ai Chat API
  slug: prorataai-chat-api
- baseURL: https://api.gist.ai
  baseurl_source: declared
  description: The Health API from ProRata.ai — 1 operation(s) for health.
  name: ProRata.ai Health API
  slug: prorataai-health-api
- baseURL: https://api.gist.ai
  baseurl_source: declared
  description: The Publishers API from ProRata.ai — 2 operation(s) for publishers.
  name: ProRata.ai Publishers API
  slug: prorataai-publishers-api
- baseURL: https://api.gist.ai
  baseurl_source: declared
  description: The Questions API from ProRata.ai — 2 operation(s) for questions.
  name: ProRata.ai Questions API
  slug: prorataai-questions-api
- baseURL: https://api.gist.ai
  baseurl_source: declared
  description: The Root API from ProRata.ai — 1 operation(s) for root.
  name: ProRata.ai Root API
  slug: prorataai-root-api
- baseURL: https://api.gist.ai
  baseurl_source: declared
  description: The Summaries API from ProRata.ai — 2 operation(s) for summaries.
  name: ProRata.ai Summaries API
  slug: prorataai-summaries-api
- baseURL: https://api.gist.ai
  baseurl_source: declared
  description: The Threads API from ProRata.ai — 2 operation(s) for threads.
  name: ProRata.ai Threads API
  slug: prorataai-threads-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/prorataai/overlays/prorataai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/prorataai-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/prorataai/security/prorataai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prorataai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prorata.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.gist.ai/docs/about-gist-services
- group: docs
  title: ''
  type: Documentation
  url: https://platform.gist.ai/docs/about-gist-services
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.gist.ai/docs/quick-start-using-widgets
- group: operate
  title: ''
  type: Support
  url: https://gist.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://gist.ai/get-the-gist
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prorata-ai
- group: start
  title: ''
  type: SignUp
  url: https://console.gist.ai/auth/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gist.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gist.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/prorataai/llms/prorataai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prorataai-llms.txt
- group: build
  href: https://artifacts.apis.io/prorataai/packages/prorataai-packages.yml
  title: ''
  type: Packages
  url: packages/prorataai-packages.yml
- group: build
  href: https://artifacts.apis.io/prorataai/packages/prorataai-packages.yml
  title: ''
  type: SDKs
  url: packages/prorataai-packages.yml
- group: design
  href: https://artifacts.apis.io/prorataai/components/prorataai-components.yml
  title: ''
  type: Components
  url: components/prorataai-components.yml
- group: agent
  href: https://artifacts.apis.io/prorataai/mcp/prorataai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prorataai-mcp.yml
- group: build
  href: https://artifacts.apis.io/prorataai/mcp/prorataai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/prorataai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/prorataai/authentication/prorataai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prorataai-authentication.yml
- group: design
  href: https://artifacts.apis.io/prorataai/conventions/prorataai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prorataai-conventions.yml
- group: design
  href: https://artifacts.apis.io/prorataai/errors/prorataai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prorataai-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/prorataai/rate-limits/prorataai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prorataai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prorataai/plans/prorataai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prorataai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prorataai/lifecycle/prorataai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prorataai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prorataai/conformance/prorataai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prorataai-conformance.yml
- group: design
  href: https://artifacts.apis.io/prorataai/data-model/prorataai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prorataai-data-model.yml
- group: start
  href: https://artifacts.apis.io/prorataai/sandbox/prorataai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/prorataai-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/prorataai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/prorataai/terms/prorataai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prorataai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prorataai/privacy/prorataai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prorataai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prorataai/eligibility/prorataai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prorataai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prorataai/ai-preferences/prorataai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prorataai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prorataai/data-license/prorataai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prorataai-data-license.yml
created: '2026-08-26'
description: ProRata.ai is an AI attribution, search and advertising company founded in 2024 by Idealab founder Bill Gross. It operates the Gist family of products — Gist Answers (an embeddable, publisher-hosted AI answer widget), Gist Content Network (a licensed publisher content corpus with revenue share), Gist Ads (advertising placed inside AI answer surfaces) and Gist GEO (generative-engine-optimization visibility tracking). Its developer surface is the Gist Developer Hub at platform.gist.ai, which publishes a public OpenAPI 3.0 contract — the "Prorata API Service" — covering chat, streaming completions, citations and attributions, threads, recommended and related questions, document summarization, publisher lookup and service health, served from https://api.gist.ai behind a Bearer API key issued at the Publisher Group level.
finops:
- has_sources: true
  method: derived
  name: ProRata.ai Finops
  primary_unit: ''
  service_category: ''
  slug: prorataai-finops
  template: true
image: https://prorata.ai/wp-content/uploads/2026/01/prorata-OGshare-OS-1.webp
layout: provider
mcp_servers:
- description: ProRata serves a remote MCP endpoint on its own developer-hub host, platform.gist.ai. A GET returns the plain-text guard "This URL can only be accessed with a MCP client." and a JSON-RPC POST is answe
  name: Gist Developer Hub MCP
  slug: gist-developer-hub-mcp
modified: '2026-08-26'
name: ProRata.ai
nav: Providers
network: true
overview: 'ProRata.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Chat API, Health API, Publishers API, and 5 more. Tagged areas include Artificial Intelligence, Search, Content, Publishing, and Advertising.


  The ProRata.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  ProRata.ai''s developer surface includes documentation, getting-started guide, support, engineering blog, signup flow, authentication, sandbox, and 26 more developer resources.'
plans:
- name: ProRata.ai Plans Pricing
  plan_count: 0
  slug: prorataai-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: ProRata.ai Rate Limits
  slug: prorataai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: ProRata.ai API Rules
  rule_count: 56
  severity_counts:
    error: 47
    hint: 0
    info: 7
    warn: 2
  slug: prorataai-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.31
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 49.6
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 45.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prorataai/prorataai-2026-09-02T152208.png
security:
- kind: authentication
  name: ProRata.ai Authentication
  slug: prorataai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ProRata.ai Domain Security
  slug: prorataai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: prorataai-ask-and-attribute
  slug: prorataai-ask-and-attribute
  url: https://artifacts.apis.io/prorataai/skills/prorataai-ask-and-attribute.md
- name: prorataai-ingest-publisher-content
  slug: prorataai-ingest-publisher-content
  url: https://artifacts.apis.io/prorataai/skills/prorataai-ingest-publisher-content.md
- name: prorataai-summarize-publisher-url
  slug: prorataai-summarize-publisher-url
  url: https://artifacts.apis.io/prorataai/skills/prorataai-summarize-publisher-url.md
slug: prorataai
tags:
- Artificial Intelligence
- Search
- Content
- Publishing
- Advertising
- Attribution
- Answer Engines
- Generative AI
- Media
- Content Licensing
website: https://prorata.ai/
---
