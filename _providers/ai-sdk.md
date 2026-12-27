---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Google Cloud AI provides a comprehensive suite of artificial intelligence services and tools, including generative models, vision, language, and agent platforms.
  name: Google AI SDK
  slug: google-ai-sdk
- description: 'Google API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-10-19); not the provider''s own document.'
  name: Google API
  slug: ai-sdk-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/ai-sdk/rate-limits/ai-sdk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ai-sdk-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/ai-sdk/llms/ai-sdk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai-sdk-llms.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googlecloudPlatform/
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.google.com/api-gateway/docs/reference
- group: design
  href: https://artifacts.apis.io/ai-sdk/rules/ai-sdk-rules.yml
  title: ''
  type: Spectral
  url: rules/ai-sdk-rules.yml
- group: design
  href: https://artifacts.apis.io/ai-sdk/json-ld/ai-sdk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ai-sdk-context.jsonld
- group: design
  href: https://artifacts.apis.io/ai-sdk/vocabulary/ai-sdk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ai-sdk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ai-sdk/data-model/ai-sdk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ai-sdk-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ai-sdk/changelog/ai-sdk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ai-sdk-changelog.yml
- group: design
  href: https://artifacts.apis.io/ai-sdk/conformance/ai-sdk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ai-sdk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ai-sdk/well-known/ai-sdk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ai-sdk-well-known.yml
- group: other
  href: https://artifacts.apis.io/ai-sdk/hosts/ai-sdk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ai-sdk-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1356324702:1792442243144326
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.google.com/docs/get-started/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.android.com/ai-in-android
- group: auth
  href: https://artifacts.apis.io/ai-sdk/security/ai-sdk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ai-sdk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ai-sdk/security/ai-sdk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-sdk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/ai
coverage:
  checked: '2026-11-12'
  detail: 'IDENTITY MISATTRIBUTION, needs human review: the G2 "AI SDK" this stub was harvested from is Vercel''s open-source TypeScript library (ai-sdk.dev, npm package "ai" from github.com/vercel/ai, 7.0.170 on 2026-11-11), not a Google product; it ships no hosted API of its own, and the Google-attributed generated contract, rate limits and MCP candidate in this repo describe unrelated surfaces.'
  evidence:
  - status: 200
    url: https://ai-sdk.dev/
  - status: 404
    url: https://ai-sdk.dev/.well-known/agent-card.json
  - status: 200
    url: https://registry.npmjs.org/ai
  reason: no-developer-program
  state: none
created: '2026-10-19'
description: Google Cloud AI provides a comprehensive suite of artificial intelligence services and tools, including generative models, vision, language, and agent platforms. The AI SDK enables developers to integrate these capabilities into applications, offering scalable, secure, and enterprise‑ready solutions across Google Cloud. It supports model selection, fine‑tuning, and deployment, with robust governance, cost controls, and multi‑modal capabilities, empowering businesses to build intelligent, automated workflows.
image: https://cloud.google.com/_static/cloud/images/social-icon-google-cloud-1200-630.png
json_schemas:
- name: PostV1BetaModelsGemini35FlashGeneratecontentRequest
  property_count: 1
  slug: ai-sdk-post-v1-beta-models-gemini35-flash-generatecontent-request
jsonld:
- class_count: 1
  name: Ai Sdk Context
  property_count: 1
  slug: ai-sdk-context
layout: provider
modified: '2026-10-19'
name: Google
nav: Providers
network: true
overview: 'Google is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Cloud, Machine Learning, and SDK.


  The Google catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Google''s developer surface includes pricing, engineering blog, API reference, changelog, sandbox, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 9
rate_limits:
- limit_count: 1
  name: Google Rate Limits
  slug: ai-sdk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Google API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: ai-sdk-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 38.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.95
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.2
    catalog_earned_first_party: 8.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 61.9
  previous_composite: 41.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ai-sdk/ai-sdk-2026-11-03T120457.png
security:
- kind: domain-security
  name: Google Domain Security
  slug: ai-sdk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Vulnerability Disclosure
  slug: ai-sdk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ai-sdk
tags:
- Company
- Artificial Intelligence
- Cloud
- Machine Learning
- SDK
website: https://cloud.google.com/ai
---
