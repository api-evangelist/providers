---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 44.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://completionkit.com/orgs/{org-slug}/api/v1
  baseurl_source: declared
  description: CompletionKit REST API (v1) for prompts, runs, responses, datasets, metrics and metric versions, metric groups, human-judge agreements, tags, provider credentials, promptfoo imports and usage, authent
  name: CompletionKit API
  slug: completionkit-com-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/completionkit-com/capabilities/completionkit-com-capability-edges.yml
  title: CompletionKit Business Capability Map
  type: CapabilityMap
  url: capabilities/completionkit-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/completionkit-com/rate-limits/completionkit-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/completionkit-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/completionkit-com/plans/completionkit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/completionkit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/completionkit-com/rules/completionkit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/completionkit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/completionkit-com/json-ld/completionkit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/completionkit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/completionkit-com/vocabulary/completionkit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/completionkit-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/completionkit-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/completionkit-com/data-model/completionkit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/completionkit-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/completionkit-com/changelog/completionkit-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/completionkit-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/completionkit-com/conventions/completionkit-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/completionkit-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/completionkit-com/conventions/completionkit-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/completionkit-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/completionkit-com/authentication/completionkit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/completionkit-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/completionkit-com/lifecycle/completionkit-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/completionkit-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/completionkit-com/errors/completionkit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/completionkit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/completionkit-com/conformance/completionkit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/completionkit-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/completionkit-com/overlays/completionkit-com-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/completionkit-com-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/completionkit-com/llms/completionkit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/completionkit-com-llms.txt
- group: build
  href: https://artifacts.apis.io/completionkit-com/mcp/completionkit-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/completionkit-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/completionkit-com/mcp/completionkit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/completionkit-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/completionkit-com/well-known/completionkit-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/completionkit-com-security.txt
- group: agent
  href: https://artifacts.apis.io/completionkit-com/well-known/completionkit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/completionkit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/completionkit-com/hosts/completionkit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/completionkit-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/completionkit-com/integrations/completionkit-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/completionkit-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/completionkit-com/vendors/completionkit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/completionkit-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://completionkit.com/
- group: auth
  href: https://artifacts.apis.io/completionkit-com/security/completionkit-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/completionkit-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/completionkit-com/security/completionkit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/completionkit-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://completionkit.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://completionkit.com/docs/api
- group: company
  title: ''
  type: Blog
  url: https://completionkit.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://completionkit.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://completionkit.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://completionkit.com/registration/new
- group: start
  title: ''
  type: Login
  url: https://completionkit.com/session/new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://completionkit.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://completionkit.com/legal/privacy
- group: auth
  title: ''
  type: Security
  url: https://completionkit.com/legal/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.completionkit.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/homemade-software-inc
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/homemade-software-inc/completion-kit
- group: commercial
  href: https://artifacts.apis.io/completionkit-com/terms/completionkit-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/completionkit-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/completionkit-com/privacy/completionkit-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/completionkit-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/completionkit-com/eligibility/completionkit-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/completionkit-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/completionkit-com/ai-preferences/completionkit-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/completionkit-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/completionkit-com/data-license/completionkit-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/completionkit-com-data-license.yml
created: '2026-11-04'
description: CompletionKit is a prompt evaluation and improvement tool for AI apps, built by Homemade Software. Teams write templated prompts, upload CSV datasets of real inputs, run them against models from OpenAI, Anthropic, Azure AI Foundry, Ollama or 100+ models via OpenRouter, and have an LLM judge score every output 1-5 against metrics they define, so they ship only prompt versions that measurably improved. It is source-available (BUSL-1.1) and offered as a hosted Cloud with a free tier, a self-hosted standalone app, or a Rails engine (completion-kit gem), with a REST API and an MCP server for coding agents.
image: https://completionkit.com/og.png
json_schemas:
- name: PatchOrgsYourOrgSlugGoesHereApiV1Metrics1Request
  property_count: 2
  slug: completionkit-com-patch-orgs-your-org-slug-goes-here-api-v1-metrics1-request
- name: PatchOrgsYourOrgSlugGoesHereApiV1ProviderCredentials1Respons
  property_count: 3
  slug: completionkit-com-patch-orgs-your-org-slug-goes-here-api-v1-provider-credentials1-respons
- name: PostOrgsYourOrgSlugGoesHereApiV1ImportsPromptfooResponse
  property_count: 3
  slug: completionkit-com-post-orgs-your-org-slug-goes-here-api-v1-imports-promptfoo-response
- name: PostOrgsYourOrgSlugGoesHereApiV1ProviderCredentialsResponse
  property_count: 3
  slug: completionkit-com-post-orgs-your-org-slug-goes-here-api-v1-provider-credentials-response
- name: PostOrgsYourOrgSlugGoesHereApiV1RunsRequest
  property_count: 3
  slug: completionkit-com-post-orgs-your-org-slug-goes-here-api-v1-runs-request
- name: PostOrgsYourOrgSlugGoesHereApiV1Runs1ResponsesResponseidMetr
  property_count: 4
  slug: completionkit-com-post-orgs-your-org-slug-goes-here-api-v1-runs1-responses-responseid-metr
jsonld:
- class_count: 23
  name: Completionkit Com Context
  property_count: 19
  slug: completionkit-com-context
layout: provider
mcp_servers:
- description: 'Official hosted MCP server for CompletionKit, documented on the API reference as "54 tools over streamable HTTP" for connecting Claude Code, Cursor or any MCP client to manage prompts, runs, datasets '
  name: CompletionKit MCP Server
  slug: completionkit-mcp-server
modified: '2026-11-04'
name: CompletionKit
nav: Providers
network: true
overview: 'CompletionKit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM, Prompt Engineering, and Evaluation.


  The CompletionKit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CompletionKit''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, pricing, signup flow, and 38 more developer resources.'
plans:
- name: CompletionKit Plans Pricing
  plan_count: 4
  slug: completionkit-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 7
  name: CompletionKit Rate Limits
  slug: completionkit-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: CompletionKit API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: completionkit-com-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 50.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.83
  coverage:
    artifact_dirs: 35
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 32.0
    discoverability: 78.3
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CompletionKit Authentication
  slug: completionkit-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CompletionKit Domain Security
  slug: completionkit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CompletionKit Vulnerability Disclosure
  slug: completionkit-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: evaluate-prompt
  slug: completionkit-com-evaluate-prompt
  url: https://artifacts.apis.io/completionkit-com/skills/completionkit-com-evaluate-prompt.md
- name: import-promptfoo
  slug: completionkit-com-import-promptfoo
  url: https://artifacts.apis.io/completionkit-com/skills/completionkit-com-import-promptfoo.md
- name: improve-judge
  slug: completionkit-com-improve-judge
  url: https://artifacts.apis.io/completionkit-com/skills/completionkit-com-improve-judge.md
slug: completionkit-com
tags:
- Company
- Artificial Intelligence
- LLM
- Prompt Engineering
- Evaluation
- Testing
- Developer Tools
- MCP
website: https://completionkit.com/
---
