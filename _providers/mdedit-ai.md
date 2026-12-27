---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    pagination_ratio: na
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
  score: 24.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for mdedit.ai, documented at https://mdedit.ai/docs
  name: mdedit.ai API
  slug: mdeditai-api
- baseURL: https://apiv2.mdedit.ai
  baseurl_source: declared
  description: 'mdedit.ai API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: mdedit.ai API
  slug: mdedit-ai-api
artifact_total: 14
asyncapis:
- description: ''
  name: Mdedit Ai Webhooks
  slug: mdedit-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/mdedit-ai/plans/mdedit-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mdedit-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mdedit-ai/rules/mdedit-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mdedit-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mdedit-ai/json-ld/mdedit-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mdedit-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mdedit-ai/vocabulary/mdedit-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mdedit-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mdedit-ai/asyncapi/mdedit-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mdedit-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mdedit-ai/data-model/mdedit-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mdedit-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/mdedit-ai/cli/mdedit-ai-cli.yml
  title: ''
  type: CLI
  url: cli/mdedit-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/mdedit-ai/authentication/mdedit-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mdedit-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/mdedit-ai/conformance/mdedit-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mdedit-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mdedit-ai/llms/mdedit-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mdedit-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/mdedit-ai/hosts/mdedit-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mdedit-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mdedit-ai/vendors/mdedit-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mdedit-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mdedit.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mdedit.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://mdedit.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.mdedit.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mdedit.ai/use-cases/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://mdedit.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://mdedit.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://mdedit.ai/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mdedit.ai/
- group: auth
  href: https://artifacts.apis.io/mdedit-ai/security/mdedit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mdedit-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mdedit.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mdedit.ai/.well-known/skills/index.json
coverage:
  checked: '2026-11-18'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://mdedit.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: mdedit.ai is an AI‑powered, offline‑first Markdown editor built for people who write technical content such as documentation, READMEs, long‑form guides, and internal notes. It provides a single workspace for drafting, reviewing, collaborating, generating technical visuals, and publishing to platforms like GitHub, WordPress, and Ghost.
image: https://mdedit.ai/images/og-image.jpg
json_schemas:
- name: GetApiConversionsResponse
  property_count: 2
  slug: mdedit-ai-get-api-conversions-response
- name: GetWorkspacesWorkspaceIdWebhooksResponse
  property_count: 1
  slug: mdedit-ai-get-workspaces-workspace-id-webhooks-response
- name: PatchWorkspacesWorkspaceidWebhooksWebhookidRequest
  property_count: 4
  slug: mdedit-ai-patch-workspaces-workspaceid-webhooks-webhookid-request
- name: PostApiKeysRequest
  property_count: 1
  slug: mdedit-ai-post-api-keys-request
- name: PostApiKeysResponse
  property_count: 1
  slug: mdedit-ai-post-api-keys-response
- name: PostWorkspacesWorkspaceIdWebhooksRequest
  property_count: 2
  slug: mdedit-ai-post-workspaces-workspace-id-webhooks-request
jsonld:
- class_count: 6
  name: Mdedit Ai Context
  property_count: 9
  slug: mdedit-ai-context
layout: provider
modified: '2026-11-18'
name: mdedit.ai
nav: Providers
network: true
overview: 'mdedit.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Markdown editor, Technical Writing, Documentation, AI Assistance, and Collaboration.


  The mdedit.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  mdedit.ai''s developer surface includes CLI, authentication, pricing, changelog, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: mdedit.ai Plans Pricing
  plan_count: 1
  slug: mdedit-ai-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: mdedit.ai API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: mdedit-ai-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 42.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.87
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 8.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 31.5
    developer_ergonomics: 59.8
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 42.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mdedit-ai/mdedit-ai-2026-12-08T230508.png
security:
- kind: authentication
  name: mdedit.ai Authentication
  slug: mdedit-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: mdedit.ai Domain Security
  slug: mdedit-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mdedit-ai
tags:
- Markdown editor
- Technical Writing
- Documentation
- AI Assistance
- Collaboration
- Offline-First
- Publishing
- Developer Tools
website: https://mdedit.ai/
---
