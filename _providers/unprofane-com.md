---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 20.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A profanity and toxicity detection API that serves as a drop‑in replacement for Google’s Perspective API.
  name: Unprofane API
  slug: unprofane-api
- baseURL: https://api.unprofane.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'A profanity and toxicity API that is hard to fool: one call answers whether a text can be shown (profanity, insults, slurs, threats, sexual content, sexual content involving a minor, which every polic'
  name: Unprofane API API
  slug: unprofane-api-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/unprofane-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unprofane-com/rules/unprofane-com-rules.yml
  title: ''
  type: Spectral
  url: rules/unprofane-com-rules.yml
- group: design
  href: https://artifacts.apis.io/unprofane-com/json-ld/unprofane-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unprofane-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/unprofane-com/vocabulary/unprofane-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unprofane-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/unprofane-com/conformance/unprofane-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unprofane-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/unprofane-com/data-model/unprofane-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unprofane-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/unprofane-com/security/unprofane-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/unprofane-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/unprofane-com/errors/unprofane-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unprofane-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/unprofane-com/llms/unprofane-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unprofane-com-llms.txt
- group: build
  href: https://artifacts.apis.io/unprofane-com/mcp/unprofane-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/unprofane-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/unprofane-com/mcp/unprofane-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unprofane-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/unprofane-com/well-known/unprofane-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unprofane-com-security.txt
- group: auth
  href: https://artifacts.apis.io/unprofane-com/well-known/unprofane-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unprofane-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/unprofane-com/well-known/unprofane-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unprofane-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/unprofane-com/hosts/unprofane-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unprofane-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/unprofane-com/vendors/unprofane-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unprofane-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/unprofane-com/packages/unprofane-com-packages.yml
  title: ''
  type: Packages
  url: packages/unprofane-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unprofane.com/legal/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://unprofane.com/status/
- group: start
  title: ''
  type: Sandbox
  url: https://unprofane.com/playground/
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@unprofane/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unprofane.com/legal/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://unprofane.com/changelog/
- group: auth
  href: https://artifacts.apis.io/unprofane-com/security/unprofane-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unprofane-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unprofane-com/security/unprofane-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unprofane-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unprofane.com/
- group: docs
  title: ''
  type: Documentation
  url: https://unprofane.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://unprofane.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://unprofane.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://unprofane.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://unprofane.com/signin/
- group: company
  title: ''
  type: Blog
  url: https://unprofane.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unprofane
- group: operate
  title: ''
  type: Contact
  url: https://unprofane.com/contact/
- group: commercial
  href: https://artifacts.apis.io/unprofane-com/terms/unprofane-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unprofane-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unprofane-com/privacy/unprofane-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unprofane-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unprofane-com/eligibility/unprofane-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unprofane-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/unprofane-com/ai-preferences/unprofane-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/unprofane-com-ai-preferences.yml
created: '2026-10-31'
description: Unprofane provides a profanity and toxicity detection API that catches leetspeak, look‑alike letters, creative spelling, and even the Scunthorpe problem. It serves as a drop‑in replacement for Google’s Perspective API, offering tiered pricing and a playground for testing. The service is built to be hard to fool, supporting any language and integrating via simple HTTP endpoints.
image: https://unprofane.com/logo.png
json_schemas:
- name: BatchRequest
  property_count: 9
  slug: unprofane-com-batch-request
- name: BatchResponse
  property_count: 2
  slug: unprofane-com-batch-response
- name: CheckRequest
  property_count: 9
  slug: unprofane-com-check-request
- name: CheckResponse
  property_count: 15
  slug: unprofane-com-check-response
- name: FeedbackRequest
  property_count: 5
  slug: unprofane-com-feedback-request
- name: UsageResponse
  property_count: 7
  slug: unprofane-com-usage-response
jsonld:
- class_count: 11
  name: Unprofane Com Context
  property_count: 46
  slug: unprofane-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.unprofane.com requiring an API key.
  name: unprofane-com MCP Server
  slug: unprofane-com-mcp-yml
modified: '2026-10-31'
name: unprofane-com
nav: Providers
network: true
overview: 'unprofane-com publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network, including Unprofane API API, and 1 more. Tagged areas include Company, Profanity Filtering, Content Moderation, Machine Learning, and Safety.


  The unprofane-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  unprofane-com''s developer surface includes sandbox, changelog, documentation, API reference, getting-started guide, pricing, signup flow, and 31 more developer resources.'
plans:
- name: unprofane-com Plans Pricing
  plan_count: 0
  slug: unprofane-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: unprofane-com Rate Limits
  slug: unprofane-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: unprofane-com API Rules
  rule_count: 14
  severity_counts:
    error: 9
    hint: 0
    info: 3
    warn: 2
  slug: unprofane-com-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.09
  coverage:
    artifact_dirs: 37
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 50.5
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unprofane-com/unprofane-com-2026-11-03T145452.png
security:
- kind: authentication
  name: unprofane-com Authentication
  slug: unprofane-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: unprofane-com Domain Security
  slug: unprofane-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: unprofane-com Vulnerability Disclosure
  slug: unprofane-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: unprofane-com
tags:
- Company
- Profanity Filtering
- Content Moderation
- Machine Learning
- Safety
website: https://unprofane.com/
---
