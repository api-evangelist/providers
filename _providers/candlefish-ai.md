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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Candlefish, Inc. Agentic Access
  operation_count: 42
  slug: candlefish-ai-agentic-access
  summary_line: 42 operations · 2 acting
api_count: 1
apis:
- description: Stateless, unauthenticated remote MCP server (JSON-RPC 2.0 over POST) exposing tools for company facts, the optical instruments, manifest proofs and verification, fit evaluation, intro scheduling, the
  name: Candlefish, Inc. MCP Server
  slug: mcp-server
- description: Stateless A2A 1.0 JSON-RPC endpoint whose SendMessage answers with read-only skills covering company facts, verification pointers, the instruments catalog and Sounding status.
  name: Candlefish, Inc. A2A Endpoint
  slug: a2a
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The A2a API from Candlefish, Inc., for a2a.
  name: Candlefish, Inc. A2a API
  slug: candlefish-ai-a2a-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Anchor.json API from Candlefish, Inc., for anchor.json.
  name: Candlefish, Inc. Anchor.json API
  slug: candlefish-ai-anchor-json-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Assets.json API from Candlefish, Inc., for assets.json.
  name: Candlefish, Inc. Assets.json API
  slug: candlefish-ai-assets-json-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Auth.md API from Candlefish, Inc., for auth.md.
  name: Candlefish, Inc. Auth.md API
  slug: candlefish-ai-auth-md-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Candlefish, Inc. Public Agent API API from Candlefish, Inc., for candlefish, inc. public agent api.
  name: Candlefish, Inc. Candlefish, Inc. Public Agent API
  slug: candlefish-ai-candlefish-inc-public-agent-api-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Checking.md API from Candlefish, Inc., for checking.md.
  name: Candlefish, Inc. Checking.md API
  slug: candlefish-ai-checking-md-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Cryptography.json API from Candlefish, Inc., for cryptography.json.
  name: Candlefish, Inc. Cryptography.json API
  slug: candlefish-ai-cryptography-json-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Descent.json API from Candlefish, Inc., for descent.json.
  name: Candlefish, Inc. Descent.json API
  slug: candlefish-ai-descent-json-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Descent.md API from Candlefish, Inc., for descent.md.
  name: Candlefish, Inc. Descent.md API
  slug: candlefish-ai-descent-md-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Facts.json API from Candlefish, Inc., for facts.json.
  name: Candlefish, Inc. Facts.json API
  slug: candlefish-ai-facts-json-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Hybrid Test Vector.json API from Candlefish, Inc., for hybrid test vector.json.
  name: Candlefish, Inc. Hybrid Test Vector.json API
  slug: candlefish-ai-hybrid-test-vector-json-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Index.md API from Candlefish, Inc., for index.md.
  name: Candlefish, Inc. Index.md API
  slug: candlefish-ai-index-md-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Instruments API from Candlefish, Inc., for instruments.
  name: Candlefish, Inc. Instruments API
  slug: candlefish-ai-instruments-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Llms Full.txt API from Candlefish, Inc., for llms full.txt.
  name: Candlefish, Inc. Llms Full.txt API
  slug: candlefish-ai-llms-full-txt-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Llms.txt API from Candlefish, Inc., for llms.txt.
  name: Candlefish, Inc. Llms.txt API
  slug: candlefish-ai-llms-txt-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Manifest.json API from Candlefish, Inc., for manifest.json.
  name: Candlefish, Inc. Manifest.json API
  slug: candlefish-ai-manifest-json-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Mcp API from Candlefish, Inc., for mcp.
  name: Candlefish, Inc. MCP API
  slug: candlefish-ai-mcp-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Openapi.json API from Candlefish, Inc., for openapi.json.
  name: Candlefish, Inc. Openapi.json API
  slug: candlefish-ai-openapi-json-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Poppy.json API from Candlefish, Inc., for poppy.json.
  name: Candlefish, Inc. Poppy.json API
  slug: candlefish-ai-poppy-json-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Privacy API from Candlefish, Inc., for privacy.
  name: Candlefish, Inc. Privacy API
  slug: candlefish-ai-privacy-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Privacy.md API from Candlefish, Inc., for privacy.md.
  name: Candlefish, Inc. Privacy.md API
  slug: candlefish-ai-privacy-md-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Release.json API from Candlefish, Inc., for release.json.
  name: Candlefish, Inc. Release.json API
  slug: candlefish-ai-release-json-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Signature.json API from Candlefish, Inc., for signature.json.
  name: Candlefish, Inc. Signature.json API
  slug: candlefish-ai-signature-json-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Soundings.json API from Candlefish, Inc., for soundings.json.
  name: Candlefish, Inc. Soundings.json API
  slug: candlefish-ai-soundings-json-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Soundline API from Candlefish, Inc., for soundline.
  name: Candlefish, Inc. Soundline API
  slug: candlefish-ai-soundline-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Soundline.md API from Candlefish, Inc., for soundline.md.
  name: Candlefish, Inc. Soundline.md API
  slug: candlefish-ai-soundline-md-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The Stage API from Candlefish, Inc., for stage.
  name: Candlefish, Inc. Stage API
  slug: candlefish-ai-stage-api
- baseURL: https://candlefish.ai
  baseurl_source: declared
  description: The .well Known API from Candlefish, Inc., for .well known.
  name: Candlefish, Inc. .well Known API
  slug: candlefish-ai-well-known-api
artifact_total: 39
common:
- group: agent
  href: https://artifacts.apis.io/candlefish-ai/agentic-access/candlefish-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/candlefish-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/candlefish-ai/rate-limits/candlefish-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/candlefish-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/candlefish-ai/rules/candlefish-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/candlefish-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/candlefish-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/candlefish-ai/cli/candlefish-ai-cli.yml
  title: ''
  type: CLI
  url: cli/candlefish-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/candlefish-ai/conventions/candlefish-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/candlefish-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/candlefish-ai/conventions/candlefish-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/candlefish-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/candlefish-ai/authentication/candlefish-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/candlefish-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/candlefish-ai/lifecycle/candlefish-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/candlefish-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/candlefish-ai/lifecycle/candlefish-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/candlefish-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/candlefish-ai/errors/candlefish-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/candlefish-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/candlefish-ai/conformance/candlefish-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/candlefish-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/candlefish-ai/llms/candlefish-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/candlefish-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/candlefish-ai/a2a/candlefish-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/candlefish-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/candlefish-ai/mcp/candlefish-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/candlefish-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/candlefish-ai/well-known/candlefish-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/candlefish-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/candlefish-ai/well-known/candlefish-ai-security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/candlefish-ai-security-security.txt
- group: agent
  href: https://artifacts.apis.io/candlefish-ai/well-known/candlefish-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/candlefish-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/candlefish-ai/hosts/candlefish-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/candlefish-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/candlefish-ai/vendors/candlefish-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/candlefish-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/candlefish-ai/packages/candlefish-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/candlefish-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/candlefish-ai/packages/candlefish-ai-packages.yml
  title: ''
  type: Packages
  url: packages/candlefish-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/candlefish-ai/security/candlefish-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/candlefish-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/candlefish-ai/security/candlefish-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/candlefish-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://candlefish.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://candlefish.ai/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://candlefish.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://candlefish.ai/index.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/candlefish-inc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://candlefish.ai/privacy/
- group: auth
  title: ''
  type: Security
  url: https://security.candlefish.ai/
- group: auth
  title: ''
  type: SecurityTxt
  url: https://candlefish.ai/.well-known/security.txt
- group: other
  title: ''
  type: APICatalog
  url: https://candlefish.ai/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://candlefish.ai/privacy/
created: '2026-12-23'
description: 'Candlefish, Inc. is an AI permanent capital company based in Denver, Colorado, founded in 2025, that plans to buy good companies and keep them, with its AI preparing routine work for people to approve. It is unrelated to the retail candle brand candlefish.com. Its public site is built as an agent-native surface: a signed OpenAPI 3.1 description, a stateless anonymous MCP server, an A2A 1.0 agent card and endpoint, Search for Agents, an RFC 9727 API catalog, and every published document provable against an offline-signed RFC 6962 Merkle manifest anchored in Sigstore Rekor.'
image: https://candlefish.ai/front/card.png
layout: provider
mcp_servers:
- description: Remote MCP server at candlefish.ai; 21 tools listed.
  name: Candlefish, Inc. MCP Server
  slug: candlefish-public
modified: '2026-12-23'
name: Candlefish, Inc.
nav: Providers
network: true
overview: 'Candlefish, Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including A2a API, Anchor.json API, Assets.json API, and 27 more. Tagged areas include Company, Agents, MCP, A2A, and Verification.


  The Candlefish, Inc. catalog on APIs.io includes 1 Spectral governance ruleset.


  Candlefish, Inc.''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, and 29 more developer resources.'
plans:
- name: Candlefish, Inc. Plans Pricing
  plan_count: 0
  slug: candlefish-ai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 6
  name: Candlefish, Inc. Rate Limits
  slug: candlefish-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Candlefish, Inc. API Rules
  rule_count: 37
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 3
  slug: candlefish-ai-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.67
  coverage:
    artifact_dirs: 23
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 52.2
    developer_ergonomics: 62.8
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Candlefish, Inc. Authentication
  slug: candlefish-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Candlefish, Inc. Domain Security
  slug: candlefish-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Candlefish, Inc. Vulnerability Disclosure
  slug: candlefish-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: verify-candlefish-document
  slug: candlefish-ai-verify-published-document
  url: https://artifacts.apis.io/candlefish-ai/skills/candlefish-ai-verify-published-document.md
slug: candlefish-ai
tags:
- Company
- Agents
- MCP
- A2A
- Verification
- Cryptography
- Transparency Logs
- Holding Company
website: https://candlefish.ai/
---
