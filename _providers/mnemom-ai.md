---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 402
  human_in_the_loop: 20
  name: Mnemom Agentic Access
  operation_count: 701
  slug: mnemom-ai-agentic-access
  summary_line: 701 operations · 402 acting · 20 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Public A2A AgentCard projection of the canonical alignment card, with embedded AAP attestation extension (cards-as-primitive Phase 5).
  name: Mnemom A2A API
  slug: mnemom-ai-a2a-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Containment policies and quarantine controls.
  name: Mnemom Agent Containment API
  slug: mnemom-ai-agent-containment-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Lightweight logical tags for bucketing an org's agents — the unscored counterpart to the scored Teams primitive. No cards, coherence, reputation, or feature gate.
  name: Mnemom Agent Groups API
  slug: mnemom-ai-agent-groups-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Agent registration, lifecycle, and metadata.
  name: Mnemom Agents API
  slug: mnemom-ai-agents-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: 'In-product Aletheia assistant MVP (issue #2195) — chat + voice adapters over one shared answer core. Gated behind ALETHEIA_SUPPORT_MVP_ENABLED + the ALETHEIA_SUPPORT_ALLOWLIST identity allowlist (whos'
  name: Mnemom Aletheia Support API
  slug: mnemom-ai-aletheia-support-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: 'In-product Aletheia voice register (MNE-1944), the customer/anon sibling of the Presentations deck voice register. DARK: feature-flag + allowlist gated, zero customer exposure until promoted; cookie/b'
  name: Mnemom Aletheia Voice API
  slug: mnemom-ai-aletheiavoice-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Alignment manifest CRUD — canonical `/v1/alignment/<scope>/<scope_id>` surface across platform / org / team / agent (cards-as-primitive Phase 4).
  name: Mnemom Alignment API
  slug: mnemom-ai-alignment-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Behavioral analysis endpoints.
  name: Mnemom Analyze API
  slug: mnemom-ai-analyze-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: AAP attestation token JWKS surface and platform-admin signing-key rotation (cards-as-primitive Phase 5).
  name: Mnemom Attestation API
  slug: mnemom-ai-attestation-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Authentication, sessions, and access management.
  name: Mnemom Auth API
  slug: mnemom-ai-auth-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Subscription, usage, and invoicing.
  name: Mnemom Billing API
  slug: mnemom-ai-billing-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Public blog content.
  name: Mnemom Blog API
  slug: mnemom-ai-blog-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Org-level alignment and protection card templates.
  name: Mnemom Card Templates API
  slug: mnemom-ai-card-templates-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Discovery surface for the 25-entry Mnemom value catalog v1 (cards-as-primitive Phase 4).
  name: Mnemom Catalog API
  slug: mnemom-ai-catalog-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Integrity checkpoints and proof artifacts.
  name: Mnemom Checkpoints API
  slug: mnemom-ai-checkpoints-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Mnemom Agent — the governed agent launcher (`mnemom agent`). The per-org feature gate the CLI checks at startup; invites and access reuse the product-invite surface with product `code`.
  name: Mnemom Code API
  slug: mnemom-ai-code-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: 'Coherence report-claim round-trip (MNE-1379): single-use claim-intent tickets that carry a report claim across the sign-up/email-confirm/return round-trip so no session token rides the URL — only the '
  name: Mnemom Coherence API
  slug: mnemom-ai-coherence-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Org-level conscience-value configuration.
  name: Mnemom Conscience Values API
  slug: mnemom-ai-conscience-values-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: GDPR Art. 7(1) append-only consent audit log (MNE-477). Public write (banner POSTs each decision); admin-only read/export. Stores a pseudonymous subject id + truncated IP only — in addition to client-
  name: Mnemom Consent API
  slug: mnemom-ai-consent-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: 'Dojo demo shared contracts (MNE-517): SimEvent SSE narrative feed + ephemeral compute-key issuance. Internal/demo surface, not customer-facing.'
  name: Mnemom Dojo API
  slug: mnemom-ai-dojo-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Domain ownership claims (DNS-TXT verified) + the public no-PII claim-status projection.
  name: Mnemom Domains API
  slug: mnemom-ai-domains-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Drift detection and resolution.
  name: Mnemom Drift API
  slug: mnemom-ai-drift-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Enforcement-mode configuration and queries.
  name: Mnemom Enforcement API
  slug: mnemom-ai-enforcement-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Authenticated in-product feedback ingest (Aletheia Customer Voice). Redacted + consent-gated + idempotent.
  name: Mnemom Feedback API
  slug: mnemom-ai-feedback-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Operator-actionable governance signals (ADR-048).
  name: Mnemom Governance API
  slug: mnemom-ai-governance-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: AIP integrity checkpoints and verdicts.
  name: Mnemom Integrity API
  slug: mnemom-ai-integrity-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Intelligence reports and queries.
  name: Mnemom Intelligence API
  slug: mnemom-ai-intelligence-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Admin-only (mnemom_staff) CRUD over the invite composer's saved, reusable invite copy (MNE-7094, 5/8 of the RG invite-permission-product epic MNE-7089). Internal/staff surface, not customer-facing.
  name: Mnemom Invite Message Template API
  slug: mnemom-ai-invite-message-template-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: 'Invitee-facing product-invite redemption (MNE-7166, 6/8 of the RG invite-permission-product epic MNE-7089). Accepting a `pinv_…` token grants product access and forwards a server-owned starter grant; '
  name: Mnemom Invites API
  slug: mnemom-ai-invites-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: License management.
  name: Mnemom Licensing API
  slug: mnemom-ai-licensing-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: MCP-server ownership claims (DNS-TXT verified on the origin domain) + the public no-PII claim-status projection for the IITR MCP-readiness rubric.
  name: Mnemom MCP Servers API
  slug: mnemom-ai-mcp-servers-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Miscellaneous operator-facing endpoints (contact, enterprise inquiries, compliance).
  name: Mnemom Misc API
  slug: mnemom-ai-misc-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: 'mu-engine ledger proxy — thin pass-through to the mnemom-mu Worker (balances, budgets, staff reads). api owns auth/RBAC/org-context; the ledger lives in mnemom-mu (issue #2357).'
  name: Mnemom Mu API
  slug: mnemom-ai-mu-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: 'Protection Network L4 thermometer read surface. Public-aggregate disclosure: any authenticated principal may read; rows carry no per-tenant identifiers.'
  name: Mnemom Network API
  slug: mnemom-ai-network-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Reactive notification channels — SSE stream + signed-webhook subscriptions for canonical card changes (cards-as-primitive Phase 5).
  name: Mnemom Notifications API
  slug: mnemom-ai-notifications-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: OAuth 2.1 authorization-code + PKCE flow for MCP clients (MNE-328). Identity delegated to Supabase GoTrue; mnemom-api mints its own short-lived MCP-scoped tokens. Includes RFC 7591 dynamic client regi
  name: Mnemom OAuth API
  slug: mnemom-ai-oauth-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: On-chain verification and proofs.
  name: Mnemom On Chain API
  slug: mnemom-ai-on-chain-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Onboarding guidance generation (MNE-5508) — LLM-driven step guidance + bounded action suggestions for customers completing onboarding checklists.
  name: Mnemom Onboarding API
  slug: mnemom-ai-onboarding-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Org-level resources and management.
  name: Mnemom Organizations API
  slug: mnemom-ai-organizations-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: The Orgs API from Mnemom — 1 operation(s) for orgs.
  name: Mnemom Orgs API
  slug: mnemom-ai-orgs-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Policy evaluation and configuration.
  name: Mnemom Policy API
  slug: mnemom-ai-policy-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Trust posture management (ADR-045).
  name: Mnemom Postures API
  slug: mnemom-ai-postures-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Investor/data-room presentations + per-viewer grants (MNE-1428, "Inside Mnemom"). Admin create/invite/revoke; authed-user read scoped to active grants. Internal/demo surface, not customer-facing.
  name: Mnemom Presentations API
  slug: mnemom-ai-presentations-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Protection manifest CRUD — canonical `/v1/protection/<scope>/<scope_id>` surface across platform / org / team / agent (cards-as-primitive Phase 4).
  name: Mnemom Protection API
  slug: mnemom-ai-protection-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Customer-facing detection-recipe surface — FN/FP reports. Distinct from the Admin recipe-promotion surface and the Internal seeding surface.
  name: Mnemom Recipes API
  slug: mnemom-ai-recipes-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Reclassification workflows.
  name: Mnemom Reclassification API
  slug: mnemom-ai-reclassification-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Per-agent reputation scores.
  name: Mnemom Reputation API
  slug: mnemom-ai-reputation-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Risk assessment endpoints.
  name: Mnemom Risk API
  slug: mnemom-ai-risk-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Safe House threat detection and quarantine.
  name: Mnemom Safe House API
  slug: mnemom-ai-safe-house-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Sideband detection queries (legacy; sunsetting).
  name: Mnemom Sideband API
  slug: mnemom-ai-sideband-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Team-level reputation aggregates.
  name: Mnemom Team Reputation API
  slug: mnemom-ai-team-reputation-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Team-scope resources.
  name: Mnemom Teams API
  slug: mnemom-ai-teams-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Mnemom-side tools registry — per-tool class+domain+schema metadata (cards-as-primitive Phase 4).
  name: Mnemom Tools API
  slug: mnemom-ai-tools-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: AP-Trace artifacts and queries.
  name: Mnemom Traces API
  slug: mnemom-ai-traces-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Append-only public log of every canonical card identity ever composed. Signed Merkle root + per-row inclusion proofs (cards-as-primitive Phase 5).
  name: Mnemom Transparency API
  slug: mnemom-ai-transparency-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Protection Network L5 public-trust surface — security advisories, IoC feed (STIX 2.1), and platform-admin CMS for both.
  name: Mnemom Trust API
  slug: mnemom-ai-trust-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Trace verification endpoints.
  name: Mnemom Verification API
  slug: mnemom-ai-verification-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Webhook event subscription management.
  name: Mnemom Webhook Notifications API
  slug: mnemom-ai-webhook-notifications-api
- baseURL: https://api.mnemom.ai/v1
  baseurl_source: declared
  description: Webhook delivery and lifecycle.
  name: Mnemom Webhooks API
  slug: mnemom-ai-webhooks-api
artifact_total: 75
common:
- group: other
  href: https://artifacts.apis.io/mnemom-ai/capabilities/mnemom-ai-capability-edges.yml
  title: Mnemom Business Capability Map
  type: CapabilityMap
  url: capabilities/mnemom-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mnemom-ai/agentic-access/mnemom-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mnemom-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mnemom-ai/rules/mnemom-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mnemom-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mnemom-ai/json-ld/mnemom-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mnemom-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mnemom-ai/vocabulary/mnemom-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mnemom-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mnemom-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mnemom-ai/data-model/mnemom-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mnemom-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/mnemom-ai/cli/mnemom-ai-cli.yml
  title: ''
  type: CLI
  url: cli/mnemom-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/mnemom-ai/changelog/mnemom-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mnemom-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/mnemom-ai/conventions/mnemom-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mnemom-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/mnemom-ai/conventions/mnemom-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mnemom-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/mnemom-ai/sandbox/mnemom-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mnemom-ai-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.mnemom.ai/
- group: auth
  href: https://artifacts.apis.io/mnemom-ai/authentication/mnemom-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mnemom-ai-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.mnemom.ai/policy/versioning.md
- group: design
  href: https://artifacts.apis.io/mnemom-ai/lifecycle/mnemom-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mnemom-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mnemom-ai/errors/mnemom-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mnemom-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mnemom-ai/conformance/mnemom-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mnemom-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mnemom-ai/llms/mnemom-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mnemom-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/mnemom-ai/a2a/mnemom-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mnemom-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/mnemom-ai/well-known/mnemom-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mnemom-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/mnemom-ai/well-known/mnemom-ai-mnemom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mnemom-ai-mnemom-security.txt
- group: agent
  href: https://artifacts.apis.io/mnemom-ai/well-known/mnemom-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mnemom-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mnemom-ai/hosts/mnemom-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mnemom-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mnemom-ai/vendors/mnemom-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mnemom-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mnemom.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://www.mnemom.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mnemom.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mnemom.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.mnemom.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mnemom
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mnemom.ai/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.mnemom.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mnemom.ai/quickstart/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mnemom.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mnemom.ai/introduction
- group: auth
  href: https://artifacts.apis.io/mnemom-ai/security/mnemom-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mnemom-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mnemom-ai/security/mnemom-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mnemom-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mnemom-ai/security/mnemom-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mnemom-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mnemom.ai/
created: '2026-11-18'
description: Mnemom provides a trust plane for the agentic internet, enabling AI agents to declare their capabilities and permissions through signed cards. Their platform offers AIP for reasoning signatures, CLPI for policy enforcement, and the AEGIS gateway that screens model calls. By leveraging cryptographic proofs, Mnemom aims to create a secure, interoperable ecosystem for AI services.
image: https://www.mnemom.ai/og-images/3c326e24cfe2.png
json_schemas:
- name: Agent
  property_count: 24
  slug: mnemom-ai-agent
- name: ComposedAlignmentCard
  property_count: 21
  slug: mnemom-ai-composed-alignment-card
- name: IntegrityCertificate
  property_count: 11
  slug: mnemom-ai-integrity-certificate
- name: ReputationScore
  property_count: 16
  slug: mnemom-ai-reputation-score
- name: UnifiedAlignmentCard
  property_count: 21
  slug: mnemom-ai-unified-alignment-card
- name: UnifiedProtectionCard
  property_count: 19
  slug: mnemom-ai-unified-protection-card
jsonld:
- class_count: 120
  name: Mnemom Ai Context
  property_count: 489
  slug: mnemom-ai-context
layout: provider
modified: '2026-11-18'
name: Mnemom
nav: Providers
network: true
overview: 'Mnemom publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 59 APIs, including A2A API, Agent Containment API, Agent Groups API, and 56 more. Tagged areas include Artificial Intelligence, Trust, Security, Agentic Internet, and Platform.


  The Mnemom catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mnemom''s developer surface includes CLI, changelog, sandbox, authentication, pricing, engineering blog, getting-started guide, and 33 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Mnemom API Rules
  rule_count: 72
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 18
  slug: mnemom-ai-rules
score:
  band: exemplar
  composite: 66.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 57.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.63
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 72.8
    developer_ergonomics: 59.9
    discoverability: 83.9
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 59
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: Mnemom Authentication
  slug: mnemom-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mnemom Domain Security
  slug: mnemom-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mnemom Vulnerability Disclosure
  slug: mnemom-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Mnemom Trust Center
  slug: mnemom-ai-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 3
skills:
- name: mnemom-ai-billing-summary
  slug: mnemom-ai-billing-summary
  url: https://artifacts.apis.io/mnemom-ai/skills/mnemom-ai-billing-summary.md
- name: mnemom-ai-create-and-view-organization
  slug: mnemom-ai-create-and-view-organization
  url: https://artifacts.apis.io/mnemom-ai/skills/mnemom-ai-create-and-view-organization.md
- name: mnemom-ai-register-and-manage-agent
  slug: mnemom-ai-register-and-manage-agent
  url: https://artifacts.apis.io/mnemom-ai/skills/mnemom-ai-register-and-manage-agent.md
slug: mnemom-ai
tags:
- Artificial Intelligence
- Trust
- Security
- Agentic Internet
- Platform
website: https://mnemom.ai/
---
