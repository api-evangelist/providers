---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 68
  human_in_the_loop: 10
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) Agentic Access
  operation_count: 140
  slug: ezolabs-net-agentic-access
  summary_line: 140 operations · 68 acting · 10 human-in-the-loop
api_count: 1
apis:
- description: Personal AI assistant compatible with OpenAI and Anthropic models.
  name: Superbot API
  slug: superbot-api
- baseURL: https://api.rent.dev
  baseurl_source: declared
  description: Keyless signup, agent keys, wallet login and recovery.
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) Accounts API
  slug: ezolabs-net-accounts-api
- baseURL: https://api.rent.dev
  baseurl_source: declared
  description: Balance, ledger, Stripe and x402 top-ups, auto-recharge.
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) Billing API
  slug: ezolabs-net-billing-api
- baseURL: https://api.rent.dev
  baseurl_source: declared
  description: Vendor credentials.
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) BYOK API
  slug: ezolabs-net-byok-api
- baseURL: https://api.rent.dev
  baseurl_source: declared
  description: RunPod GPU pods on your own key.
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) GPU pods API
  slug: ezolabs-net-gpu-pods-api
- baseURL: https://api.rent.dev
  baseurl_source: declared
  description: API keys and per-key spend limits.
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) Keys API
  slug: ezolabs-net-keys-api
- baseURL: https://api.rent.dev
  baseurl_source: declared
  description: AIP-151 long-running operations.
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) Operations API
  slug: ezolabs-net-operations-api
- baseURL: https://api.rent.dev
  baseurl_source: declared
  description: 'The provider catalog: who sells compute, what they sell and what their terms permit.'
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) Providers API
  slug: ezolabs-net-providers-api
- baseURL: https://api.rent.dev
  baseurl_source: declared
  description: Price per task, own and vendor.
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) Quotes API
  slug: ezolabs-net-quotes-api
- baseURL: https://api.rent.dev
  baseurl_source: declared
  description: Sandboxes on the native API.
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) Sandboxes API
  slug: ezolabs-net-sandboxes-api
- baseURL: https://api.rent.dev
  baseurl_source: declared
  description: Service health.
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) Status API
  slug: ezolabs-net-status-api
- baseURL: https://api.rent.dev
  baseurl_source: declared
  description: 'Partner supply: enrol nodes, manage them, read their earnings and payouts.'
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) Supply API
  slug: ezolabs-net-supply-api
- baseURL: https://api.rent.dev
  baseurl_source: declared
  description: Usage and showback.
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) Usage API
  slug: ezolabs-net-usage-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/ezolabs-net/agentic-access/ezolabs-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ezolabs-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ezolabs-net/rules/ezolabs-net-rules.yml
  title: ''
  type: Spectral
  url: rules/ezolabs-net-rules.yml
- group: design
  href: https://artifacts.apis.io/ezolabs-net/json-ld/ezolabs-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ezolabs-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/ezolabs-net/vocabulary/ezolabs-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ezolabs-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ezolabs-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ezolabs-net/data-model/ezolabs-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ezolabs-net-data-model.yml
- group: build
  href: https://artifacts.apis.io/ezolabs-net/cli/ezolabs-net-cli.yml
  title: ''
  type: CLI
  url: cli/ezolabs-net-cli.yml
- group: design
  href: https://artifacts.apis.io/ezolabs-net/conventions/ezolabs-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ezolabs-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/ezolabs-net/conventions/ezolabs-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ezolabs-net-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ezolabs-net/authentication/ezolabs-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ezolabs-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/ezolabs-net/errors/ezolabs-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ezolabs-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ezolabs-net/conformance/ezolabs-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ezolabs-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ezolabs-net/llms/ezolabs-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ezolabs-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/ezolabs-net/mcp/ezolabs-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ezolabs-net-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ezolabs-net/well-known/ezolabs-net-superbot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ezolabs-net-superbot-security.txt
- group: auth
  href: https://artifacts.apis.io/ezolabs-net/well-known/ezolabs-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ezolabs-net-security.txt
- group: auth
  href: https://artifacts.apis.io/ezolabs-net/well-known/ezolabs-net-api-superbot-gg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ezolabs-net-api-superbot-gg-security.txt
- group: agent
  href: https://artifacts.apis.io/ezolabs-net/well-known/ezolabs-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ezolabs-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/ezolabs-net/hosts/ezolabs-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ezolabs-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/ezolabs-net/vendors/ezolabs-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ezolabs-net-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://ezolabs.net/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ezolabs/
- group: auth
  href: https://artifacts.apis.io/ezolabs-net/security/ezolabs-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ezolabs-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ezolabs-net/security/ezolabs-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezolabs-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ezolabs.net/
- group: docs
  title: ''
  type: Documentation
  url: https://rent.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.rent.dev/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://rent.dev/docs/agents
- group: commercial
  title: ''
  type: Pricing
  url: https://superbot.gg/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ezolabs.net/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ezolabs.net/terms
- group: docs
  title: ''
  type: Documentation
  url: https://rent.dev/docs
created: '2026-12-20'
description: EZO Labs Inc. builds AI-powered tools and platforms that enable developers and enterprises to create, rent, and manage intelligent agents. Their product suite includes Superbot, a private AI assistant compatible with OpenAI and Anthropic models; Rent.dev, a sandbox environment where agents can be rented by the second; Pokayoke.sh, a security‑focused AI agent; and Make.fun, a bounty platform for AI‑driven coding challenges. The company emphasizes fast, private AI services without requiring user accounts, and provides extensive documentation and security reviews for its offerings.
image: https://ezolabs.net/assets/og.png
json_schemas:
- name: CreateByokCredentialRequest
  property_count: 0
  slug: ezolabs-net-create-byok-credential-request
- name: CreateSandboxRequest
  property_count: 10
  slug: ezolabs-net-create-sandbox-request
- name: GpuPod
  property_count: 18
  slug: ezolabs-net-gpu-pod
- name: Sandbox
  property_count: 22
  slug: ezolabs-net-sandbox
- name: SupplyEarnings
  property_count: 9
  slug: ezolabs-net-supply-earnings
- name: SupplyNode
  property_count: 18
  slug: ezolabs-net-supply-node
jsonld:
- class_count: 120
  name: Ezolabs Net Context
  property_count: 323
  slug: ezolabs-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.superbot.gg.
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) MCP Server
  slug: ezolabs-net-mcp-yml
modified: '2026-12-20'
name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun)
nav: Providers
network: true
overview: 'EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accounts API, Billing API, BYOK API, and 10 more. Tagged areas include Company, Artificial Intelligence, Agents, Platform, and Developer Tools.


  The EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun)''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, and 26 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) API Rules
  rule_count: 61
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 13
  slug: ezolabs-net-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.22
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 14.3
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
      marker_coverage: 0.0
      total: 12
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
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) Authentication
  slug: ezolabs-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) Domain Security
  slug: ezolabs-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EZO Labs Inc. (superbot, rent.dev, pokayoke, make.fun) Vulnerability Disclosure
  slug: ezolabs-net-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: ezolabs-net-create-account-bind-agent
  slug: ezolabs-net-create-account-bind-agent
  url: https://artifacts.apis.io/ezolabs-net/skills/ezolabs-net-create-account-bind-agent.md
- name: ezolabs-net-create-and-run-sandbox
  slug: ezolabs-net-create-and-run-sandbox
  url: https://artifacts.apis.io/ezolabs-net/skills/ezolabs-net-create-and-run-sandbox.md
- name: ezolabs-net-create-and-use-gpu-pod
  slug: ezolabs-net-create-and-use-gpu-pod
  url: https://artifacts.apis.io/ezolabs-net/skills/ezolabs-net-create-and-use-gpu-pod.md
- name: ezolabs-net-supply-enroll-and-claim
  slug: ezolabs-net-supply-enroll-and-claim
  url: https://artifacts.apis.io/ezolabs-net/skills/ezolabs-net-supply-enroll-and-claim.md
slug: ezolabs-net
tags:
- Company
- Artificial Intelligence
- Agents
- Platform
- Developer Tools
website: https://ezolabs.net/
---
