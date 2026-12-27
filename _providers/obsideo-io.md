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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Obsideo Agentic Access
  operation_count: 26
  slug: obsideo-io-agentic-access
  summary_line: 26 operations · 17 acting
api_count: 1
apis:
- description: S3-compatible object storage gateway (AWS SigV4, path-style addressing, region us-east-1) for putting, getting, listing and deleting objects that are replicated three ways and continuously proven with
  name: Obsideo S3-Compatible Storage
  slug: obsideo-s3-storage
- description: Public, keyless JSON feed from the Obsideo coordinator describing the live storage provider fleet, failure domains, objects under contract, capacity and proof results, recomputed every 60 seconds; als
  name: Obsideo Network Feed
  slug: obsideo-network-feed
- description: Official local (stdio) MCP server, registry name io.obsideo/mcp, run with npx obsideo-mcp. Exposes trial, signup, client-side-encrypted put/get, ls, rm, possession verify, usage, plan, upgrade, portal
  name: Obsideo MCP Server
  slug: obsideo-mcp-server
- baseURL: https://signup.obsideo.io
  baseurl_source: declared
  description: The Account API from Obsideo, for account.
  name: Obsideo Account API
  slug: obsideo-io-account-api
- baseURL: https://signup.obsideo.io
  baseurl_source: declared
  description: The Auth API from Obsideo, for auth.
  name: Obsideo Auth API
  slug: obsideo-io-auth-api
- baseURL: https://signup.obsideo.io
  baseurl_source: declared
  description: The Billing API from Obsideo, for billing.
  name: Obsideo Billing API
  slug: obsideo-io-billing-api
- baseURL: https://signup.obsideo.io
  baseurl_source: declared
  description: The Health API from Obsideo, for health.
  name: Obsideo Health API
  slug: obsideo-io-health-api
- baseURL: https://signup.obsideo.io
  baseurl_source: declared
  description: The Import API from Obsideo, for import.
  name: Obsideo Import API
  slug: obsideo-io-import-api
- baseURL: https://signup.obsideo.io
  baseurl_source: declared
  description: The Notices API from Obsideo, for notices.
  name: Obsideo Notices API
  slug: obsideo-io-notices-api
- baseURL: https://signup.obsideo.io
  baseurl_source: declared
  description: The Shares API from Obsideo, for shares.
  name: Obsideo Shares API
  slug: obsideo-io-shares-api
- baseURL: https://signup.obsideo.io
  baseurl_source: declared
  description: The Trial API from Obsideo, for trial.
  name: Obsideo Trial API
  slug: obsideo-io-trial-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/obsideo-io/agentic-access/obsideo-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/obsideo-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/obsideo-io/rate-limits/obsideo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/obsideo-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/obsideo-io/plans/obsideo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/obsideo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/obsideo-io/rules/obsideo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/obsideo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/obsideo-io/json-ld/obsideo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/obsideo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/obsideo-io/vocabulary/obsideo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/obsideo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/obsideo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/obsideo-io/data-model/obsideo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/obsideo-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/obsideo-io/cli/obsideo-io-cli.yml
  title: ''
  type: CLI
  url: cli/obsideo-io-cli.yml
- group: design
  href: https://artifacts.apis.io/obsideo-io/conventions/obsideo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/obsideo-io-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://coordinator.obsideo.io/health
- group: design
  href: https://artifacts.apis.io/obsideo-io/lifecycle/obsideo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/obsideo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/obsideo-io/errors/obsideo-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/obsideo-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/obsideo-io/errors/obsideo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/obsideo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/obsideo-io/conformance/obsideo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/obsideo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/obsideo-io/llms/obsideo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/obsideo-io-llms.txt
- group: build
  href: https://artifacts.apis.io/obsideo-io/mcp/obsideo-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/obsideo-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/obsideo-io/mcp/obsideo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/obsideo-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/obsideo-io/well-known/obsideo-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/obsideo-io-security.txt
- group: agent
  href: https://artifacts.apis.io/obsideo-io/well-known/obsideo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/obsideo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/obsideo-io/hosts/obsideo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/obsideo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/obsideo-io/integrations/obsideo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/obsideo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/obsideo-io/vendors/obsideo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/obsideo-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/obsideo-io/packages/obsideo-io-packages.yml
  title: ''
  type: SDKs
  url: packages/obsideo-io-packages.yml
- group: build
  href: https://artifacts.apis.io/obsideo-io/packages/obsideo-io-packages.yml
  title: ''
  type: Packages
  url: packages/obsideo-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://obsideo.io/security/
- group: docs
  title: ''
  type: APIReference
  url: https://obsideo.io/agents.md
- group: auth
  href: https://artifacts.apis.io/obsideo-io/authentication/obsideo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/obsideo-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://obsideo.io/
- group: auth
  href: https://artifacts.apis.io/obsideo-io/security/obsideo-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/obsideo-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/obsideo-io/security/obsideo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obsideo-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://obsideo.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://obsideo.io/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Regan-Milne
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Regan-Milne/obsideo-provider
- group: start
  title: ''
  type: Login
  url: https://obsideo.io/drive/
- group: start
  title: ''
  type: SignUp
  url: https://obsideo.io/start/
- group: commercial
  title: ''
  type: Pricing
  url: https://obsideo.io/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://obsideo.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://obsideo.io/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://obsideo.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://obsideo.io/privacy/
- group: other
  title: ''
  type: ExitAssistance
  url: https://obsideo.io/terms/
created: '2026-12-25'
description: 'Obsideo (operated by Obsideo Technologies Inc., British Columbia, Canada) runs an encrypted, S3-compatible object storage network: customers encrypt client-side before upload, each object is replicated to three independent storage provider nodes, and every stored object is continuously re-challenged with chunk-level merkle possession proofs, with providers paid only for proofs they pass. Developers and AI agents reach it through a self-serve email-OTP Signup API (plus a no-email proof-of-work trial), the S3 gateway at s3.obsideo.io, a TypeScript SDK, a Python CLI and a local MCP server.'
image: https://obsideo.io/og-home-2.png
json_schemas:
- name: CheckoutRequest
  property_count: 2
  slug: obsideo-io-checkout-request
- name: EmailPrefsRequest
  property_count: 3
  slug: obsideo-io-email-prefs-request
- name: ShareInviteRequest
  property_count: 4
  slug: obsideo-io-share-invite-request
- name: StartRequest
  property_count: 2
  slug: obsideo-io-start-request
- name: TrialRedeemRequest
  property_count: 5
  slug: obsideo-io-trial-redeem-request
- name: VerifyRequest
  property_count: 5
  slug: obsideo-io-verify-request
jsonld:
- class_count: 15
  name: Obsideo Io Context
  property_count: 28
  slug: obsideo-io-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 13 tools listed.
  name: Obsideo MCP server
  slug: io-obsideo-mcp
modified: '2026-12-25'
name: Obsideo
nav: Providers
network: true
overview: 'Obsideo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Auth API, Billing API, and 8 more. Tagged areas include Company, Storage, Object Storage, S3 Compatible, and Encryption.


  The Obsideo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Obsideo''s developer surface includes CLI, API reference, authentication, documentation, getting-started guide, signup flow, pricing, and 36 more developer resources.'
plans:
- name: Obsideo Plans Pricing
  plan_count: 3
  slug: obsideo-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Obsideo Rate Limits
  slug: obsideo-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Obsideo API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 4
  slug: obsideo-io-rules
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.03
      facet: regulatory
      mean: 15.1
      score: 42.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.4
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 57.6
    discoverability: 81.7
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Obsideo Authentication
  slug: obsideo-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Obsideo Domain Security
  slug: obsideo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Obsideo Vulnerability Disclosure
  slug: obsideo-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: obsideo-agent-trial
  slug: obsideo-io-agent-trial
  url: https://artifacts.apis.io/obsideo-io/skills/obsideo-io-agent-trial.md
- name: obsideo-email-signup
  slug: obsideo-io-email-signup
  url: https://artifacts.apis.io/obsideo-io/skills/obsideo-io-email-signup.md
slug: obsideo-io
tags:
- Company
- Storage
- Object Storage
- S3 Compatible
- Encryption
- Backups
- Decentralized Storage
- MCP
website: https://obsideo.io/
---
