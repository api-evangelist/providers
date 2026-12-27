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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 49.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: ProofLedger Agentic Access
  operation_count: 11
  slug: proofledger-io-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 1
apis:
- baseURL: https://proofledger.io
  baseurl_source: declared
  description: 'Submit and retrieve blockchain-anchored timestamp proofs. Requires an API key, available on every plan including Free (Free 100 API proofs a month; Developer 1,000 and Platform 10,000, then $0.01 per '
  name: ProofLedger Proofs API
  slug: proofledger-io-proofs-api
- baseURL: https://proofledger.io
  baseurl_source: declared
  description: Public, no-auth lookup of a proof by SHA-256 hash.
  name: ProofLedger Verification API
  slug: proofledger-io-verification-api
- baseURL: https://proofledger.io
  baseurl_source: declared
  description: Signed notifications when a proof is anchored.
  name: ProofLedger Webhooks API
  slug: proofledger-io-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Proofledger Io Webhooks
  slug: proofledger-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/proofledger-io/agentic-access/proofledger-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/proofledger-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/proofledger-io/rate-limits/proofledger-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/proofledger-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/proofledger-io/plans/proofledger-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proofledger-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/proofledger-io/rules/proofledger-io-rules.yml
  title: ''
  type: Spectral
  url: rules/proofledger-io-rules.yml
- group: design
  href: https://artifacts.apis.io/proofledger-io/json-ld/proofledger-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/proofledger-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/proofledger-io/vocabulary/proofledger-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proofledger-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/proofledger-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/proofledger-io/asyncapi/proofledger-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/proofledger-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/proofledger-io/data-model/proofledger-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proofledger-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/proofledger-io/components/proofledger-io-components.yml
  title: ''
  type: Components
  url: components/proofledger-io-components.yml
- group: build
  href: https://artifacts.apis.io/proofledger-io/cli/proofledger-io-cli.yml
  title: ''
  type: CLI
  url: cli/proofledger-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/proofledger-io/changelog/proofledger-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/proofledger-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/proofledger-io/conventions/proofledger-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/proofledger-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/proofledger-io/conventions/proofledger-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/proofledger-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://proofledger.io/security
- group: operate
  title: ''
  type: Deprecation
  url: https://proofledger.io/api-terms
- group: design
  href: https://artifacts.apis.io/proofledger-io/lifecycle/proofledger-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/proofledger-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/proofledger-io/errors/proofledger-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/proofledger-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/proofledger-io/conformance/proofledger-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proofledger-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/proofledger-io/llms/proofledger-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proofledger-io-llms.txt
- group: build
  href: https://artifacts.apis.io/proofledger-io/mcp/proofledger-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/proofledger-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/proofledger-io/mcp/proofledger-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/proofledger-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/proofledger-io/well-known/proofledger-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proofledger-io-security.txt
- group: agent
  href: https://artifacts.apis.io/proofledger-io/well-known/proofledger-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proofledger-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/proofledger-io/hosts/proofledger-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proofledger-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/proofledger-io/integrations/proofledger-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/proofledger-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/proofledger-io/packages/proofledger-io-packages.yml
  title: ''
  type: SDKs
  url: packages/proofledger-io-packages.yml
- group: build
  href: https://artifacts.apis.io/proofledger-io/packages/proofledger-io-packages.yml
  title: ''
  type: Packages
  url: packages/proofledger-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/proofledger-io/authentication/proofledger-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proofledger-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/proofledger-io/security/proofledger-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proofledger-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proofledger-io/security/proofledger-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proofledger-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proofledger.io/
- group: docs
  title: ''
  type: APIReference
  url: https://proofledger.io/api.html
- group: docs
  title: ''
  type: Documentation
  url: https://proofledger.io/api.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://proofledger.io/platforms
- group: start
  title: ''
  type: GettingStarted
  url: https://proofledger.io/platforms#quickstart
- group: company
  title: ''
  type: Blog
  url: https://proofledger.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://proofledger.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fulcrum-Enterprises
- group: start
  title: ''
  type: Login
  url: https://proofledger.io/login.html
- group: build
  title: ''
  type: Postman
  url: https://proofledger.io/proofledger.postman_collection.json
- group: commercial
  title: ''
  type: Pricing
  url: https://proofledger.io/pricing.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proofledger.io/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proofledger.io/terms.html
- group: commercial
  title: API Terms
  type: TermsOfService
  url: https://proofledger.io/api-terms
- group: operate
  title: ''
  type: Support
  url: https://proofledger.io/support.html
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Fulcrum-Enterprises/verify-proof
- group: other
  title: ''
  type: Subprocessors
  url: https://proofledger.io/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://proofledger.io/privacy.html
- group: operate
  title: ''
  type: IncidentNotification
  url: https://proofledger.io/api-terms
- group: other
  title: ''
  type: ExitAssistance
  url: https://proofledger.io/api-terms
created: '2026-12-25'
description: 'ProofLedger (operated by ProofLedger LLC) is a proof-of-existence API: a client hashes a file locally with SHA-256, sends only the hash, and ProofLedger anchors it in its own public transaction on the Polygon blockchain, issuing a signed certificate and a public verification page. The REST API covers single and batch proof submission with caller-supplied external IDs and Idempotency-Key replay, proof status, a no-auth public verify lookup, signed webhooks when an anchor lands, and proof bundles in the open-source verify-proof format so anyone can check a proof offline without ProofLedger. The verify-proof package (PyPI and npm) ships a CLI, API clients and a local stdio MCP server for AI assistants, including agent run receipts. It was surfaced in the API Evangelist harvest via the MCP registry entry for verify-proof.'
image: https://proofledger.io/apple-touch-icon.png
json_schemas:
- name: Bundle
  property_count: 20
  slug: proofledger-io-bundle
- name: Proof
  property_count: 25
  slug: proofledger-io-proof
- name: ProofSummary
  property_count: 17
  slug: proofledger-io-proof-summary
- name: SubmitProofRequest
  property_count: 4
  slug: proofledger-io-submit-proof-request
- name: SubmittedProof
  property_count: 18
  slug: proofledger-io-submitted-proof
- name: VerifyResult
  property_count: 7
  slug: proofledger-io-verify-result
jsonld:
- class_count: 11
  name: Proofledger Io Context
  property_count: 61
  slug: proofledger-io-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 12 tools listed.
  name: ProofLedger MCP Server
  slug: io-github-csolomon0704-prog-verify-proof
modified: '2026-12-25'
name: ProofLedger
nav: Providers
network: true
overview: 'ProofLedger publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Proofs API, Verification API, and Webhooks API. Tagged areas include Company, Proof of Existence, Timestamping, Blockchain, and Polygon.


  The ProofLedger catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ProofLedger''s developer surface includes CLI, changelog, authentication, API reference, documentation, getting-started guide, engineering blog, and 44 more developer resources.'
plans:
- name: ProofLedger Plans Pricing
  plan_count: 4
  slug: proofledger-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 6
  name: ProofLedger Rate Limits
  slug: proofledger-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: ProofLedger API Rules
  rule_count: 67
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 3
  slug: proofledger-io-rules
score:
  band: exemplar
  composite: 73.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.59
      facet: regulatory
      mean: 15.1
      score: 45.7
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 67.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.67
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 78.5
    discoverability: 81.7
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: ProofLedger Authentication
  slug: proofledger-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ProofLedger Domain Security
  slug: proofledger-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ProofLedger Vulnerability Disclosure
  slug: proofledger-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: proofledger-io-anchor-a-file
  slug: proofledger-io-anchor-a-file
  url: https://artifacts.apis.io/proofledger-io/skills/proofledger-io-anchor-a-file.md
- name: proofledger-io-batch-anchor
  slug: proofledger-io-batch-anchor
  url: https://artifacts.apis.io/proofledger-io/skills/proofledger-io-batch-anchor.md
- name: proofledger-io-verify-a-hash
  slug: proofledger-io-verify-a-hash
  url: https://artifacts.apis.io/proofledger-io/skills/proofledger-io-verify-a-hash.md
- name: proofledger-io-webhook-on-anchor
  slug: proofledger-io-webhook-on-anchor
  url: https://artifacts.apis.io/proofledger-io/skills/proofledger-io-webhook-on-anchor.md
slug: proofledger-io
tags:
- Company
- Proof of Existence
- Timestamping
- Blockchain
- Polygon
- Hashing
- Digital Evidence
- Webhook
- MCP
- Agent Run Receipts
website: https://proofledger.io/
---
