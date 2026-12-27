---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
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
    operation_distinctiveness: false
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
  score: 53.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: TaskHawk Systems Agentic Access
  operation_count: 27
  slug: taskhawktech-com-agentic-access
  summary_line: 27 operations · 16 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Submit a versioned opaque envelope through an enrolled private integration. The public contract carries only body and schema; enrollment is required.
  name: TaskHawk Opaque Event Interface
  slug: taskhawk-opaque-event-interface
- baseURL: https://governance.taskhawktech.com
  baseurl_source: declared
  description: Payment surface discovery for clients before attempting a paid call. 1. `GET /payment/health` - rail challenge and configuration status. 2. `GET /payment/quote?endpoint=/path` - per-endpoint price acr
  name: TaskHawk Systems Billing API
  phrasing_intents:
  - id: getPaymentDiscovery
    intent: Get payment rail status and all endpoint prices
    question: Can I get rail health and the price of every paid endpoint in one call?
  - id: headPaymentDiscovery
    intent: Check payment discovery headers without a body
    question: Can I send a HEAD request to the payment discovery endpoint to see if pricing changed?
  - id: getPaymentBadge
    intent: Get a compact payment rail status badge
    question: Is there a Shields.io badge showing how many payment rails are configured?
  - id: headPaymentBadge
    intent: Check the payment badge headers without a body
    question: Can I HEAD the payment badge endpoint to confirm it is reachable?
  - id: getPaymentQuote
    intent: Get the per-rail price for one endpoint
    question: How much will a single call to a specific paid endpoint cost on each rail?
  - id: getPaymentHealth
    intent: Check payment health headers without a body
    question: Can I send a HEAD request to payment health just to see if it responds?
  - id: getPaymentHealth
    intent: Check which payment rails are configured
    question: Which payment rails are enabled right now, and why are any disabled?
  phrasing_ops: 7
  slug: taskhawktech-com-billing-api
- description: The Events API from TaskHawk Systems — 1 operation(s) for events.
  name: TaskHawk Systems Events API
  phrasing_intents:
  - id: submitOpaqueEvent
    intent: Submit an opaque event envelope
    question: How do I send an opaque event envelope to TaskHawk?
  phrasing_ops: 1
  slug: taskhawktech-com-events-api
- baseURL: https://governance.taskhawktech.com
  baseurl_source: declared
  description: 'Public governance operations: verify, attest, bind, verify-outcome, and bundle. Successful operations return endpoint-specific evidence; provenance-capable operations append audit records.'
  name: TaskHawk Systems Governance API
  phrasing_intents:
  - id: verify-action
    intent: Check a proposed agent action against policy
    question: How do I check whether an agent's proposed action is allowed by policy before it runs?
  - id: attest-action
    intent: Record a provenance attestation for an agent action
    question: How do I log what my agent did into a tamper-evident, hash-chained record?
  - id: bind-intent
    intent: Bind a declared intent to an agent command
    question: How can I prove a command was issued in service of a specific declared intent?
  - id: verify-outcome
    intent: Confirm an executed action met its declared intent
    question: How do I check that an action my agent already executed actually achieved its intent?
  - id: generate-bundle
    intent: Generate a compliance evidence bundle for an agent
    question: How do I export certifier-grade compliance evidence for one of my agents?
  - id: mpp-create-session
    intent: Open a governed streaming payment session
    question: How do I let an agent stream payments within a fixed budget and time window?
  - id: mpp-heartbeat
    intent: Report mid-session spend for a drift check
    question: How do I check an active payment session for budget overruns or unauthorized services?
  - id: mpp-close-session
    intent: Close a streaming payment session
    question: How do I end a streaming payment session and seal its provenance record?
  phrasing_ops: 8
  slug: taskhawktech-com-governance-api
- baseURL: https://governance.taskhawktech.com
  baseurl_source: declared
  description: The media API from TaskHawk Systems — 7 operation(s) for media.
  name: TaskHawk Systems Media API
  phrasing_intents:
  - id: media_capabilities_media_capabilities_get
    intent: Get the media authority's capabilities
    question: What can the media attestation service do, in machine-readable form?
  - id: media_verify_tool_media_verify_get
    intent: Open the browser media verifier page
    question: Is there a web page where a person can verify a media file without uploading it?
  - id: verify_media_media_verify_post
    intent: Verify a media file hash against its certificate
    question: How do I check that a file's hash matches its attestation certificate?
  - id: media_certificate_status_media_status__certificate_id__get
    intent: Check a media certificate's lifecycle status
    question: Has a media certificate been approved, denied or revoked?
  - id: approve_media_certificate_media_approve__certificate_id__post
    intent: Approve or deny a certificate for campaign use
    question: How do I approve an attested asset for use in a brand campaign?
  - id: revoke_media_certificate_media_revoke__certificate_id__post
    intent: Revoke a media attestation certificate
    question: How do I revoke a media certificate that should no longer be trusted?
  - id: attest_media_media_attest_post
    intent: Attest a media file's integrity by its hash
    question: How do I get a signed certificate proving a photo or video hasn't been altered?
  - id: lookup_certificate_media_verify__certificate_id__get
    intent: Look up a full media attestation certificate
    question: How do I retrieve the full attestation certificate for independent verification?
  phrasing_ops: 8
  slug: taskhawktech-com-media-api
- baseURL: https://governance.taskhawktech.com
  baseurl_source: declared
  description: 'Prompt injection detection. DeBERTa-v3 classifier with sub-second inference. Trial allowance: 10 scans/day per IP.'
  name: TaskHawk Systems Shield API
  phrasing_intents:
  - id: shield-scan
    intent: Scan a prompt for injection attacks (paid)
    question: How do I check a prompt for injection attacks with my API key?
  - id: shield-scan-free
    intent: Scan a prompt for injection attacks for free
    question: Is there a free prompt injection scan I can use without signing up?
  phrasing_ops: 2
  slug: taskhawktech-com-shield-api
- baseURL: https://governance.taskhawktech.com
  baseurl_source: declared
  description: Self-serve API key provisioning. No email or credit card required. 1,000-call trial allowance.
  name: TaskHawk Systems Signup API
  phrasing_intents:
  - id: signup
    intent: Get a trial API key for an agent
    question: How do I get a trial API key without a credit card or email?
  phrasing_ops: 1
  slug: taskhawktech-com-signup-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/taskhawktech-com/agentic-access/taskhawktech-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taskhawktech-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/taskhawktech-com/rate-limits/taskhawktech-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taskhawktech-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taskhawktech-com/plans/taskhawktech-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taskhawktech-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/taskhawktech-com/rules/taskhawktech-com-rules.yml
  title: ''
  type: Spectral
  url: rules/taskhawktech-com-rules.yml
- group: design
  href: https://artifacts.apis.io/taskhawktech-com/json-ld/taskhawktech-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taskhawktech-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/taskhawktech-com/vocabulary/taskhawktech-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taskhawktech-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/taskhawktech-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/taskhawktech-com/data-model/taskhawktech-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taskhawktech-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/taskhawktech-com/changelog/taskhawktech-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/taskhawktech-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/taskhawktech-com/conventions/taskhawktech-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/taskhawktech-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/taskhawktech-com/conventions/taskhawktech-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/taskhawktech-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/taskhawktech-com/authentication/taskhawktech-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taskhawktech-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/taskhawktech-com/scopes/taskhawktech-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/taskhawktech-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/taskhawktech-com/lifecycle/taskhawktech-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/taskhawktech-com-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://governance.taskhawktech.com/status
- group: design
  href: https://artifacts.apis.io/taskhawktech-com/lifecycle/taskhawktech-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/taskhawktech-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/taskhawktech-com/errors/taskhawktech-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taskhawktech-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taskhawktech-com/conformance/taskhawktech-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taskhawktech-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/taskhawktech-com/overlays/taskhawktech-com-billing-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/taskhawktech-com-billing-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/taskhawktech-com/llms/taskhawktech-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taskhawktech-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/taskhawktech-com/llms/taskhawktech-com-governance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taskhawktech-com-governance-llms.txt
- group: other
  href: https://artifacts.apis.io/taskhawktech-com/a2a/taskhawktech-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/taskhawktech-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/taskhawktech-com/mcp/taskhawktech-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/taskhawktech-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/taskhawktech-com/mcp/taskhawktech-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/taskhawktech-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/taskhawktech-com/well-known/taskhawktech-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taskhawktech-com-security.txt
- group: auth
  href: https://artifacts.apis.io/taskhawktech-com/well-known/taskhawktech-com-governance-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taskhawktech-com-governance-security.txt
- group: agent
  href: https://artifacts.apis.io/taskhawktech-com/well-known/taskhawktech-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taskhawktech-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/taskhawktech-com/hosts/taskhawktech-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taskhawktech-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/taskhawktech-com/integrations/taskhawktech-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/taskhawktech-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/taskhawktech-com/vendors/taskhawktech-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taskhawktech-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/taskhawktech-com/packages/taskhawktech-com-packages.yml
  title: ''
  type: SDKs
  url: packages/taskhawktech-com-packages.yml
- group: build
  href: https://artifacts.apis.io/taskhawktech-com/packages/taskhawktech-com-packages.yml
  title: ''
  type: Packages
  url: packages/taskhawktech-com-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://taskhawktech.com/newsroom
- group: auth
  href: https://artifacts.apis.io/taskhawktech-com/security/taskhawktech-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taskhawktech-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taskhawktech-com/security/taskhawktech-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taskhawktech-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taskhawktech.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://taskhawktech.com/platform
- group: docs
  title: ''
  type: Documentation
  url: https://taskhawktech.com/platform
- group: start
  title: ''
  type: GettingStarted
  url: https://taskhawktech.com/platform
- group: operate
  title: ''
  type: Support
  url: https://taskhawktech.com/legal/support
- group: commercial
  title: ''
  type: Pricing
  url: https://taskhawktech.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taskhawktech.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taskhawktech.com/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://taskhawktech.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taskhawk-systems
- group: agent
  title: ''
  type: LLMsTxt
  url: https://taskhawktech.com/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://taskhawktech.com/legal/privacy
- group: other
  title: ''
  type: APIsJSON
  url: https://taskhawktech.com/apis.json
- group: other
  title: ''
  type: X-APICatalog
  url: https://taskhawktech.com/.well-known/api-catalog
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://taskhawktech.com/legal/security
- group: operate
  title: ''
  type: Contact
  url: https://taskhawktech.com/contact
- group: commercial
  href: https://artifacts.apis.io/taskhawktech-com/terms/taskhawktech-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/taskhawktech-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/taskhawktech-com/privacy/taskhawktech-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/taskhawktech-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/taskhawktech-com/eligibility/taskhawktech-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/taskhawktech-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/taskhawktech-com/ai-preferences/taskhawktech-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/taskhawktech-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/taskhawktech-com/data-license/taskhawktech-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/taskhawktech-com-data-license.yml
created: '2026-09-19'
description: TaskHawk Systems, LLC (Charlottesville, Virginia) develops runtime authorization and enforcement for AI agents, software and autonomous systems. Their flagship product, Kevros, binds authority to intended actions, enforces decisions at the point of use, and provides verifiable evidence of outcomes. The platform supports independent HALT control, post‑quantum cryptography, formal verification, and machine‑payment protocols (x402, L402). Public integration uses a versioned opaque envelope requiring enrollment, with documentation and schemas available online. More information can be found at https://taskhawktech.com/.
finops:
- has_sources: true
  method: derived
  name: TaskHawk Systems Finops
  primary_unit: subscription
  service_category: ''
  slug: taskhawktech-com-finops
  template: false
image: https://taskhawktech.com/assets/brand/wordmark-light.svg
jsonld:
- class_count: 39
  name: Taskhawktech Com Context
  property_count: 172
  slug: taskhawktech-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at governance.taskhawktech.com over streamable HTTP requiring an API key; 9 tools listed.
  name: TaskHawk Systems MCP Server
  slug: kevros-governance-api
modified: '2026-11-08'
name: TaskHawk Systems
nav: Providers
network: true
overview: 'TaskHawk Systems publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including TaskHawk Opaque Event Interface, Billing API, Events API, and 4 more. Tagged areas include AI Governance, Agent Security, Runtime Enforcement, Policy Enforcement, and Provenance.


  The TaskHawk Systems catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TaskHawk Systems'' developer surface includes changelog, authentication, documentation, getting-started guide, support, pricing, and 50 more developer resources.'
plans:
- name: TaskHawk Systems Plans Pricing
  plan_count: 4
  slug: taskhawktech-com-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: TaskHawk Systems Rate Limits
  slug: taskhawktech-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: TaskHawk Systems API Rules
  rule_count: 70
  severity_counts:
    error: 61
    hint: 0
    info: 5
    warn: 4
  slug: taskhawktech-com-rules
scopes:
- name: TaskHawk Systems Scopes
  scope_count: 7
  slug: taskhawktech-com-scopes
  summary_line: 7 scopes
score:
  band: exemplar
  composite: 69.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.92
      facet: regulatory
      mean: 13.3
      score: 46.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.59
  coverage:
    artifact_dirs: 43
    catalog_earned: 81.2
    catalog_earned_first_party: 24.0
    catalog_gap: 33.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 71.3
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 71.4
  previous_composite: 69.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 46.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/taskhawktech-com/taskhawktech-com-2026-10-11T130651.png
security:
- kind: authentication
  name: TaskHawk Systems Authentication
  slug: taskhawktech-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TaskHawk Systems Domain Security
  slug: taskhawktech-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TaskHawk Systems Vulnerability Disclosure
  slug: taskhawktech-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: bind-an-intent-verify-its-outcome-export-the-evidence
  slug: taskhawktech-com-bind-intent-and-audit
  url: https://artifacts.apis.io/taskhawktech-com/skills/taskhawktech-com-bind-intent-and-audit.md
- name: issue-and-verify-a-media-authority-certificate
  slug: taskhawktech-com-media-attest-and-verify
  url: https://artifacts.apis.io/taskhawktech-com/skills/taskhawktech-com-media-attest-and-verify.md
- name: Verify an action before executing it
  slug: taskhawktech-com-verify-before-act
  url: https://artifacts.apis.io/taskhawktech-com/skills/taskhawktech-com-verify-before-act.md
slug: taskhawktech-com
tags:
- AI Governance
- Agent Security
- Runtime Enforcement
- Policy Enforcement
- Provenance
- Compliance
- Prompt Injection Detection
- Media Attestation
- Post-Quantum Cryptography
- Formal Verification
- x402
- L402
- Machine Payments
- MCP
- A2A
- Agent-Native
- Government
- Defense
website: https://taskhawktech.com/
---
