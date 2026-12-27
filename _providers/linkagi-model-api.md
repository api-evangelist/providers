---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.linktoagi.com
  baseurl_source: declared
  description: Messages-shaped route advertised by the service. The route reaches authentication without a key; authenticated native compatibility has not been verified in the latest evidence set.
  name: LinkAGI Model API Anthropic-style route API
  slug: linkagi-model-api-anthropic-style-route-api
- baseURL: https://api.linktoagi.com
  baseurl_source: declared
  description: Inspect the models visible to the current token group.
  name: LinkAGI Model API Discovery API
  slug: linkagi-model-api-discovery-api
- baseURL: https://api.linktoagi.com
  baseurl_source: declared
  description: generateContent-shaped route advertised by the service. The route reaches authentication without a key; authenticated native compatibility has not been verified in the latest evidence set.
  name: LinkAGI Model API Gemini-style route API
  slug: linkagi-model-api-gemini-style-route-api
- baseURL: https://api.linktoagi.com
  baseurl_source: declared
  description: OpenAI-compatible Chat Completions and Responses routes.
  name: LinkAGI Model API OpenAI compatible API
  slug: linkagi-model-api-openai-compatible-api
- baseURL: https://api.linktoagi.com
  baseurl_source: declared
  conformant_ops: 1
  description: Unauthenticated service status and live pricing metadata.
  name: LinkAGI Model API Public metadata API
  slug: linkagi-model-api-public-metadata-api
artifact_total: 16
collections:
- collection_type: open
  name: LinkAGI Anthropic-style route API
  slug: open-linkagi-model-api-anthropic-style-route-api
- collection_type: open
  name: LinkAGI Discovery API
  slug: open-linkagi-model-api-discovery-api
- collection_type: open
  name: LinkAGI Gemini-style route API
  slug: open-linkagi-model-api-gemini-style-route-api
- collection_type: open
  name: LinkAGI OpenAI compatible API
  slug: open-linkagi-model-api-openai-compatible-api
- collection_type: open
  name: LinkAGI Public metadata API
  slug: open-linkagi-model-api-public-metadata-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.linktoagi.com/
- group: agent
  href: https://artifacts.apis.io/linkagi-model-api/mcp/linkagi-model-api-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/linkagi-model-api-mcp.yml
- group: other
  href: https://artifacts.apis.io/linkagi-model-api/overlays/linkagi-model-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/linkagi-model-api-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/linkagi-model-api/security/linkagi-model-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkagi-model-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/linkagi-model-api/authentication/linkagi-model-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkagi-model-api-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.linktoagi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.linktoagi.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.linktoagi.com/codex-api.html
- group: operate
  title: ''
  type: Support
  url: https://docs.linktoagi.com/about.html#support
- group: company
  title: ''
  type: Blog
  url: https://docs.linktoagi.com/articles/
- group: company
  title: ''
  type: BlogRSS
  url: https://docs.linktoagi.com/feed.xml
- group: build
  title: ''
  type: GitHub
  url: https://github.com/16871233/linkagi-api-starter
- group: commercial
  title: ''
  type: Pricing
  url: https://api.linktoagi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://api.linktoagi.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.linktoagi.com/user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.linktoagi.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.linktoagi.com/status.html
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/lhs-1-s-team/linkagi-api/collection/8nl8r40/linkagi-api
- group: other
  title: ''
  type: APIsJSON
  url: https://docs.linktoagi.com/apis.json
- group: agent
  href: https://artifacts.apis.io/linkagi-model-api/llms/linkagi-model-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkagi-model-api-llms.txt
- group: operate
  href: https://artifacts.apis.io/linkagi-model-api/changelog/linkagi-model-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linkagi-model-api-changelog.yml
- group: design
  href: https://artifacts.apis.io/linkagi-model-api/lifecycle/linkagi-model-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linkagi-model-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/linkagi-model-api/conventions/linkagi-model-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linkagi-model-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/linkagi-model-api/errors/linkagi-model-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linkagi-model-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/linkagi-model-api/conformance/linkagi-model-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linkagi-model-api-conformance.yml
- group: build
  href: https://artifacts.apis.io/linkagi-model-api/packages/linkagi-model-api-packages.yml
  title: ''
  type: Packages
  url: packages/linkagi-model-api-packages.yml
- group: agent
  href: https://artifacts.apis.io/linkagi-model-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/linkagi-model-api/terms/linkagi-model-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linkagi-model-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linkagi-model-api/privacy/linkagi-model-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linkagi-model-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linkagi-model-api/eligibility/linkagi-model-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/linkagi-model-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/linkagi-model-api/ai-preferences/linkagi-model-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/linkagi-model-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/linkagi-model-api/data-license/linkagi-model-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/linkagi-model-api-data-license.yml
created: '2026-08-04'
description: 'LinkAGI is a Chinese third-party AI API relay (中转站) that fronts a pool of upstream model accounts behind a single host, api.linktoagi.com, and re-exposes them on three imitated vendor protocols: OpenAI-compatible Chat Completions and Responses, an Anthropic Messages-shaped route, and a Gemini generateContent-shaped route. It is sold to developers running Codex, Claude Code, Gemini CLI and desktop chat clients who want a CNY, prepaid, pay-as-you-go base-URL swap instead of a foreign card and a vendor account. A token belongs to a group (号池) that decides which models it can address and at what billing ratio; the live model and price table is published unauthenticated at /api/pricing. The service runs the open-source New API gateway and publishes a first-party OpenAPI 3.1, APIs.json, llms.txt and Postman collection, plus an unusually candid evidence boundary that marks its Anthropic and Gemini compatibility as advertised but unverified.'
image: https://api.linktoagi.com/favicon.svg
layout: provider
modified: '2026-08-09'
name: LinkAGI Model API
nav: Providers
network: true
overview: 'LinkAGI Model API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Anthropic-style route API, Discovery API, Gemini-style route API, and 2 more. Tagged areas include Artificial Intelligence, LLM, AI API Gateway, Relay, and OpenAI-Compatible.


  The LinkAGI Model API catalog on APIs.io includes 1 Spectral governance ruleset.


  LinkAGI Model API''s developer surface includes authentication, documentation, getting-started guide, support, engineering blog, GitHub presence, pricing, and 25 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: LinkAGI Model API API Rules
  rule_count: 70
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 2
  slug: linkagi-model-api-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.73
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 65.8
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 38.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/linkagi-model-api/linkagi-model-api-2026-08-17T081030.png
security:
- kind: authentication
  name: LinkAGI Model API Authentication
  slug: linkagi-model-api-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: LinkAGI Model API Domain Security
  slug: linkagi-model-api-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: Point Codex at LinkAGI and call the Responses route
  slug: linkagi-model-api-codex-responses
  url: https://artifacts.apis.io/linkagi-model-api/skills/linkagi-model-api-codex-responses.md
- name: Select a live model and call LinkAGI Chat Completions
  slug: linkagi-model-api-select-model-and-chat
  url: https://artifacts.apis.io/linkagi-model-api/skills/linkagi-model-api-select-model-and-chat.md
- name: Use the LinkAGI Anthropic-style and Gemini-style routes
  slug: linkagi-model-api-vendor-protocol-routes
  url: https://artifacts.apis.io/linkagi-model-api/skills/linkagi-model-api-vendor-protocol-routes.md
slug: linkagi-model-api
tags:
- Artificial Intelligence
- LLM
- AI API Gateway
- Relay
- OpenAI-Compatible
- Anthropic Compatible
- Gemini-compatible
- Developer Tools
- CLI coding agents
- Model Routing
- China
website: https://www.linktoagi.com/
---
