---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: MyAi Network Agentic Access
  operation_count: 30
  slug: myaitoken-io-agentic-access
  summary_line: 30 operations · 16 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.myaitoken.io/v1
  baseurl_source: declared
  description: Prices, quotes, balance and checkout (USD)
  name: MyAi Network Billing API
  slug: myaitoken-io-billing-api
- baseURL: https://status.myaitoken.io
  baseurl_source: declared
  description: The Confirm API from MyAi Network, for confirm.
  name: MyAi Network Confirm API
  slug: myaitoken-io-confirm-api
- baseURL: https://status.myaitoken.io
  baseurl_source: declared
  description: The Healthz API from MyAi Network, for healthz.
  name: MyAi Network Healthz API
  slug: myaitoken-io-healthz-api
- baseURL: https://status.myaitoken.io
  baseurl_source: declared
  description: The Incidents API from MyAi Network, for incidents.
  name: MyAi Network Incidents API
  slug: myaitoken-io-incidents-api
- baseURL: https://status.myaitoken.io
  baseurl_source: declared
  description: The Incidents.json API from MyAi Network, for incidents.json.
  name: MyAi Network Incidents.json API
  slug: myaitoken-io-incidents-json-api
- baseURL: https://api.myaitoken.io/v1
  baseurl_source: declared
  description: Submit and manage AI inference jobs
  name: MyAi Network Inference API
  slug: myaitoken-io-inference-api
- baseURL: https://api.myaitoken.io/v1
  baseurl_source: declared
  description: Free trial keys
  name: MyAi Network Keys API
  slug: myaitoken-io-keys-api
- baseURL: https://api.myaitoken.io/v1
  baseurl_source: declared
  description: The KYT (Infinihash) API from MyAi Network, for kyt (infinihash).
  name: MyAi Network KYT (Infinihash) API
  slug: myaitoken-io-kyt-infinihash-api
- baseURL: https://status.myaitoken.io
  baseurl_source: declared
  description: The Status.infinihash.com API from MyAi Network, for status.infinihash.com.
  name: MyAi Network Status.infinihash.com API
  slug: myaitoken-io-status-infinihash-com-api
- baseURL: https://status.myaitoken.io
  baseurl_source: declared
  description: The Status.json API from MyAi Network, for status.json.
  name: MyAi Network Status.json API
  slug: myaitoken-io-status-json-api
- baseURL: https://status.myaitoken.io
  baseurl_source: declared
  description: The Subscribe API from MyAi Network, for subscribe.
  name: MyAi Network Subscribe API
  slug: myaitoken-io-subscribe-api
- baseURL: https://api.myaitoken.io/v1
  baseurl_source: declared
  description: Batch audio transcription
  name: MyAi Network Transcription API
  slug: myaitoken-io-transcription-api
- baseURL: https://status.myaitoken.io
  baseurl_source: declared
  description: The Unsubscribe API from MyAi Network, for unsubscribe.
  name: MyAi Network Unsubscribe API
  slug: myaitoken-io-unsubscribe-api
- baseURL: https://api.myaitoken.io/v1
  baseurl_source: declared
  description: The Chat Completions API from MyAi Network, for chat completions.
  name: MyAi Network Chat Completions API
  slug: myaitoken-io-chat-completions-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/myaitoken-io/agentic-access/myaitoken-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myaitoken-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/myaitoken-io/rate-limits/myaitoken-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/myaitoken-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/myaitoken-io/plans/myaitoken-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myaitoken-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/myaitoken-io/rules/myaitoken-io-rules.yml
  title: ''
  type: Spectral
  url: rules/myaitoken-io-rules.yml
- group: design
  href: https://artifacts.apis.io/myaitoken-io/json-ld/myaitoken-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/myaitoken-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/myaitoken-io/vocabulary/myaitoken-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/myaitoken-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/myaitoken-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/myaitoken-io/data-model/myaitoken-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/myaitoken-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/myaitoken-io/conventions/myaitoken-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/myaitoken-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/myaitoken-io/sandbox/myaitoken-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/myaitoken-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://myaitoken.io/trust
- group: auth
  href: https://artifacts.apis.io/myaitoken-io/authentication/myaitoken-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myaitoken-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/myaitoken-io/lifecycle/myaitoken-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/myaitoken-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/myaitoken-io/errors/myaitoken-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/myaitoken-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/myaitoken-io/conformance/myaitoken-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myaitoken-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/myaitoken-io/overlays/myaitoken-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/myaitoken-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/myaitoken-io/llms/myaitoken-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myaitoken-io-llms.txt
- group: other
  href: https://artifacts.apis.io/myaitoken-io/a2a/myaitoken-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/myaitoken-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/myaitoken-io/mcp/myaitoken-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/myaitoken-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/myaitoken-io/mcp/myaitoken-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/myaitoken-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/myaitoken-io/well-known/myaitoken-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/myaitoken-io-security.txt
- group: agent
  href: https://artifacts.apis.io/myaitoken-io/well-known/myaitoken-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myaitoken-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/myaitoken-io/hosts/myaitoken-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/myaitoken-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/myaitoken-io/integrations/myaitoken-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/myaitoken-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/myaitoken-io/vendors/myaitoken-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/myaitoken-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/myaitoken-io/packages/myaitoken-io-packages.yml
  title: ''
  type: SDKs
  url: packages/myaitoken-io-packages.yml
- group: build
  href: https://artifacts.apis.io/myaitoken-io/packages/myaitoken-io-packages.yml
  title: ''
  type: Packages
  url: packages/myaitoken-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/myaitoken-io/security/myaitoken-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/myaitoken-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/myaitoken-io/security/myaitoken-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/myaitoken-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/myaitoken-io/security/myaitoken-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myaitoken-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myaitoken.io/
- group: docs
  title: ''
  type: Documentation
  url: https://myaitoken.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://myaitoken.io/start
- group: company
  title: ''
  type: Blog
  url: https://myaitoken.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://myaitoken.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myaitoken.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myaitoken.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://myaitoken.io/security
- group: auth
  title: ''
  type: TrustCenterPage
  url: https://myaitoken.io/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://status.myaitoken.io/
- group: operate
  title: ''
  type: Support
  url: https://support.infinihash.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Infinihash
- group: other
  title: ''
  type: Leadership
  url: https://myaitoken.io/team
- group: start
  title: ''
  type: Login
  url: https://myaitoken.io/login
- group: operate
  title: ''
  type: Community
  url: https://myaitoken.io/community
- group: company
  title: ''
  type: PressKit
  url: https://myaitoken.io/press-kit
- group: agent
  title: ''
  type: LLMsTxt
  url: https://myaitoken.io/llms.txt
- group: other
  title: ''
  type: X
  url: https://x.com/MyAIToken_io
created: '2026-12-24'
description: MyAi Network (operated by Infinihash LLC, Detroit, Michigan) runs an OpenAI-compatible AI inference API and a done-for-you podcast and back-catalog transcription service on a network of independently owned GPUs. Developers get API keys with flat per-job pricing by model size, batch transcription and Whisper-style audio endpoints, and an ADK; GPU owners can run a provider node and earn payouts in USD or USDT. Its 'tokens' are AI tokens, not a cryptocurrency.
image: https://myaitoken.io/og-image.png
json_schemas:
- name: SubscribeBody
  property_count: 1
  slug: myaitoken-io-subscribe-body
jsonld:
- class_count: 3
  name: Myaitoken Io Context
  property_count: 5
  slug: myaitoken-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.myaitoken.io over streamable HTTP requiring OAuth; 8 tools listed.
  name: MyAi Network MCP Server
  slug: myai
modified: '2026-12-24'
name: MyAi Network
nav: Providers
network: true
overview: 'MyAi Network publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Billing API, Confirm API, Healthz API, and 11 more. Tagged areas include Company, Artificial Intelligence, Inference, OpenAI-Compatible, and GPU.


  The MyAi Network catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MyAi Network''s developer surface includes sandbox, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 41 more developer resources.'
plans:
- name: MyAi Network Plans Pricing
  plan_count: 10
  slug: myaitoken-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: MyAi Network Rate Limits
  slug: myaitoken-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: MyAi Network API Rules
  rule_count: 50
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 3
  slug: myaitoken-io-rules
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.42
  coverage:
    artifact_dirs: 28
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 55.2
    discoverability: 91.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MyAi Network Authentication
  slug: myaitoken-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MyAi Network Domain Security
  slug: myaitoken-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MyAi Network Vulnerability Disclosure
  slug: myaitoken-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: MyAi Network Trust Center
  slug: myaitoken-io-trust-center
  summary_line: GDPR
skill_count: 7
skills:
- name: myaitoken-io-check-balance-and-top-up
  slug: myaitoken-io-check-balance-and-top-up
  url: https://artifacts.apis.io/myaitoken-io/skills/myaitoken-io-check-balance-and-top-up.md
- name: myaitoken-io-manage-agent-keys
  slug: myaitoken-io-manage-agent-keys
  url: https://artifacts.apis.io/myaitoken-io/skills/myaitoken-io-manage-agent-keys.md
- name: myaitoken-io-mint-a-capped-agent-key
  slug: myaitoken-io-mint-a-capped-agent-key
  url: https://artifacts.apis.io/myaitoken-io/skills/myaitoken-io-mint-a-capped-agent-key.md
- name: myaitoken-io-run-a-priced-chat-job
  slug: myaitoken-io-run-a-priced-chat-job
  url: https://artifacts.apis.io/myaitoken-io/skills/myaitoken-io-run-a-priced-chat-job.md
- name: myaitoken-io-subscribe-flow
  slug: myaitoken-io-subscribe-flow
  url: https://artifacts.apis.io/myaitoken-io/skills/myaitoken-io-subscribe-flow.md
- name: myaitoken-io-transcribe-audio-batch
  slug: myaitoken-io-transcribe-audio-batch
  url: https://artifacts.apis.io/myaitoken-io/skills/myaitoken-io-transcribe-audio-batch.md
- name: myaitoken-io-transcribe-batch
  slug: myaitoken-io-transcribe-batch
  url: https://artifacts.apis.io/myaitoken-io/skills/myaitoken-io-transcribe-batch.md
slug: myaitoken-io
tags:
- Company
- Artificial Intelligence
- Inference
- OpenAI-Compatible
- GPU
- Transcription
- Speech-to-Text
- Decentralized Compute
website: https://myaitoken.io/
---
