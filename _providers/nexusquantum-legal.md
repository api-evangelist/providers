---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 156
  human_in_the_loop: 8
  name: Quantum Nexus Agentic Access
  operation_count: 295
  slug: nexusquantum-legal-agentic-access
  summary_line: 295 operations · 156 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: 'User-scoped endpoints for the key owner (E6 self-service): DSR export, profile (`account/me`, bar-association, complete-profile), analytics, entitlements, CCPA opt-out, model-request, billing-settings'
  name: Quantum Nexus Account API
  slug: nexusquantum-legal-account-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: 'READ-only platform administration (E5a). 18 GET endpoints, 0 credits, which loopback-forward to the internal route `/api/admin/*` (single source of truth for admin access). They require the DEDICATED '
  name: 'Quantum Nexus Admin (scope: admin) API'
  slug: nexusquantum-legal-admin-scope-admin-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: Legal document analysis and case-law search endpoints.
  name: Quantum Nexus Analysis API
  slug: nexusquantum-legal-analysis-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: The Async API from Quantum Nexus — 6 operation(s) for async.
  name: Quantum Nexus Async API
  slug: nexusquantum-legal-async-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: 'Air passenger compensation and carrier liability, one endpoint per regime: EU261 (Regulation (EC) No 261/2004 and Regulation (EU) 2026/2202), UK261, the Montreal Convention 1999, the Warsaw Convention'
  name: Quantum Nexus Aviation API
  slug: nexusquantum-legal-aviation-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: 'Billing for the key owner (E6): balance/plans/history summary (`billing/summary`) and firm-scoped per-case billing with CSV (`firm/billing/case/{caseId}`). Read-only, 0 credits, ownership by the key ('
  name: Quantum Nexus Billing API
  slug: nexusquantum-legal-billing-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: 'Bus and coach passenger rights under Regulation (EU) No 181/2011 in the EU and the EEA: continuation, re-routing or reimbursement, the 50 % compensation when the carrier does not offer that choice, an'
  name: Quantum Nexus Bus API
  slug: nexusquantum-legal-bus-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: 'Management of the firm''s own LLM engine (Bring-Your-Own-LLM): CRUD + health check of provider configurations (`openai_compatible`, `anthropic`, `bedrock`), firm-scoped OWNER-ONLY, WRITE-ONLY encrypted'
  name: Quantum Nexus BYO LLM API
  slug: nexusquantum-legal-byo-llm-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: The BYO-Perception API from Quantum Nexus — 3 operation(s) for byo-perception.
  name: Quantum Nexus BYO Perception API
  slug: nexusquantum-legal-byo-perception-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: The BYO-Screening API from Quantum Nexus — 2 operation(s) for byo-screening.
  name: Quantum Nexus BYO Screening API
  slug: nexusquantum-legal-byo-screening-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: 'Claims for loss of, damage to or delay of goods carried by road under the CMR Convention and its 1978 Protocol, one assessment per possible forum: the instrument and the cap, the recoverable ceiling, '
  name: Quantum Nexus Cargo API
  slug: nexusquantum-legal-cargo-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: The Cases API from Quantum Nexus — 24 operation(s) for cases.
  name: Quantum Nexus Cases API
  slug: nexusquantum-legal-cases-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: Bidirectional link between in-force statutory articles and the CENDOJ judgments that apply them.
  name: Quantum Nexus Cross Reference API
  slug: nexusquantum-legal-cross-reference-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: Spanish LEC deadline calculator with CGPJ national + regional holidays (17 autonomous communities).
  name: Quantum Nexus Deadlines API
  slug: nexusquantum-legal-deadlines-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: Discovery, configuration and usage-metrics endpoints.
  name: Quantum Nexus Discovery API
  slug: nexusquantum-legal-discovery-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: The DMS API from Quantum Nexus — 1 operation(s) for dms.
  name: Quantum Nexus DMS API
  slug: nexusquantum-legal-dms-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: The Firm Management API from Quantum Nexus — 6 operation(s) for firm management.
  name: Quantum Nexus Firm Management API
  slug: nexusquantum-legal-firm-management-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: The Firm Memory API from Quantum Nexus — 3 operation(s) for firm memory.
  name: Quantum Nexus Firm Memory API
  slug: nexusquantum-legal-firm-memory-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: 'Governance layer (Phase 1): pull event bus (`GET /api/v1/events`), credits ledger (`GET /api/v1/credits/ledger`), and offline-verifiable Ed25519 attestations (public JWKS `GET /api/v1/attestations/key'
  name: Quantum Nexus Governance API
  slug: nexusquantum-legal-governance-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: 'Management of the key owner''s DMS/GCal connections (E7): list DMS connections, aggregate integration status (gcal/dms/inbound/sso), GCal status, file listing for the connected Box, disconnects, deadli'
  name: Quantum Nexus Integrations API
  slug: nexusquantum-legal-integrations-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: Legal analytics (litigation rates, reporting judges, companies, most-litigated/most-cited statutes, citation graph, macro KPIs, subject matter, votes, predictor, corpus-stats) + export-pdf (binary) an
  name: Quantum Nexus Jurimetrics API
  slug: nexusquantum-legal-jurimetrics-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: Statute law in force — literal, in-force-as-of-date citations from the consolidated official gazette. Structure available under the Premium tier; ingestion is activated by contract.
  name: Quantum Nexus Legislation API
  slug: nexusquantum-legal-legislation-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: The Multi-tenancy API from Quantum Nexus — 4 operation(s) for multi-tenancy.
  name: Quantum Nexus Multi Tenancy API
  slug: nexusquantum-legal-multi-tenancy-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: REST wrappers for the MCP nodes (consulta, opinion, doctrine, draft, adversarial, red team, multi-jurisdiction comparison). They forward to the internal route, aggregate the stream server-side and ret
  name: Quantum Nexus Nodes API
  slug: nexusquantum-legal-nodes-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: 'Notifications for the key owner (L3b): listing with `unread_count` and read/unread marking. Ownership `.eq(user_id, userId)`, 0 credits, scope mcp|*. Thin loopback to `/api/notifications`. Curated rea'
  name: Quantum Nexus Notifications API
  slug: nexusquantum-legal-notifications-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: 'Payment initiation for the key owner (E6, checkout→URL/token): Paddle/NOWPayments checkout, multi-provider subscription, content add-on and entitlement reads. Jurisdiction-agnostic where applicable (n'
  name: Quantum Nexus Payments API
  slug: nexusquantum-legal-payments-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: 'Rail passenger rights under Regulation (EU) 2021/782 in the EU and the EEA: compensation for delays, missed connections, reimbursement, re-routing and assistance, with the national exemptions read on '
  name: Quantum Nexus Rail API
  slug: nexusquantum-legal-rail-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: Sandbox endpoints with pre-canned responses, no LLM. They do not consume credits but require an account with a balance (no free trial) — except keys flagged by the operator with `sandbox_unbilled` (no
  name: Quantum Nexus Sandbox API
  slug: nexusquantum-legal-sandbox-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: Enterprise IP allowlist + credential management.
  name: Quantum Nexus Security API
  slug: nexusquantum-legal-security-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: 'Rights of passengers travelling by sea and inland waterway under Regulation (EU) No 1177/2010 in the EU and the EEA: compensation for delay in arrival, re-routing or reimbursement and assistance, with'
  name: Quantum Nexus Ship API
  slug: nexusquantum-legal-ship-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: The SLA API from Quantum Nexus — 1 operation(s) for sla.
  name: Quantum Nexus SLA API
  slug: nexusquantum-legal-sla-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: 'Workflow automation for the key owner (L3b): workflow CRUD (own + global templates) and execution with run history. Thin loopback to `/api/studio/*` (single source of debit/ownership). CRUD 0 credits;'
  name: Quantum Nexus Studio API
  slug: nexusquantum-legal-studio-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: 'CLIENT support center (E6): tickets (list/open/detail/close), messages and dispute-output. Ownership `.eq(user_id, userId)` (404 if not yours), 0 credits, scope mcp|*. Curated MCP tools: `nexus_suppor'
  name: Quantum Nexus Support API
  slug: nexusquantum-legal-support-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: The Time tracking API from Quantum Nexus — 3 operation(s) for time tracking.
  name: Quantum Nexus Time tracking API
  slug: nexusquantum-legal-time-tracking-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: HMAC-SHA256 signed webhooks + delivery inspection.
  name: Quantum Nexus Webhooks API
  slug: nexusquantum-legal-webhooks-api
- baseURL: https://legal.nexusquantum.legal
  baseurl_source: declared
  description: The White-label API from Quantum Nexus — 1 operation(s) for white-label.
  name: Quantum Nexus White Label API
  slug: nexusquantum-legal-white-label-api
artifact_total: 54
common:
- group: other
  href: https://artifacts.apis.io/nexusquantum-legal/capabilities/nexusquantum-legal-capability-edges.yml
  title: Quantum Nexus Business Capability Map
  type: CapabilityMap
  url: capabilities/nexusquantum-legal-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nexusquantum-legal/agentic-access/nexusquantum-legal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nexusquantum-legal-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nexusquantum-legal/plans/nexusquantum-legal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexusquantum-legal-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nexusquantum-legal/rules/nexusquantum-legal-rules.yml
  title: ''
  type: Spectral
  url: rules/nexusquantum-legal-rules.yml
- group: design
  href: https://artifacts.apis.io/nexusquantum-legal/json-ld/nexusquantum-legal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nexusquantum-legal-context.jsonld
- group: design
  href: https://artifacts.apis.io/nexusquantum-legal/vocabulary/nexusquantum-legal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nexusquantum-legal-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nexusquantum-legal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nexusquantum-legal/data-model/nexusquantum-legal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexusquantum-legal-data-model.yml
- group: design
  href: https://artifacts.apis.io/nexusquantum-legal/conventions/nexusquantum-legal-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nexusquantum-legal-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexusquantum-legal/conventions/nexusquantum-legal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexusquantum-legal-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://nexusquantum.legal/trust
- group: auth
  title: ''
  type: Security
  url: https://nexusquantum.legal/legal/security-policy
- group: design
  href: https://artifacts.apis.io/nexusquantum-legal/errors/nexusquantum-legal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexusquantum-legal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nexusquantum-legal/conformance/nexusquantum-legal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexusquantum-legal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nexusquantum-legal/llms/nexusquantum-legal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexusquantum-legal-llms.txt
- group: auth
  href: https://artifacts.apis.io/nexusquantum-legal/well-known/nexusquantum-legal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nexusquantum-legal-security.txt
- group: auth
  href: https://artifacts.apis.io/nexusquantum-legal/well-known/nexusquantum-legal-legal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nexusquantum-legal-legal-security.txt
- group: auth
  href: https://artifacts.apis.io/nexusquantum-legal/well-known/nexusquantum-legal-grundnorm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nexusquantum-legal-grundnorm-security.txt
- group: agent
  href: https://artifacts.apis.io/nexusquantum-legal/well-known/nexusquantum-legal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexusquantum-legal-well-known.yml
- group: other
  href: https://artifacts.apis.io/nexusquantum-legal/hosts/nexusquantum-legal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexusquantum-legal-hosts.yml
- group: other
  href: https://artifacts.apis.io/nexusquantum-legal/vendors/nexusquantum-legal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nexusquantum-legal-vendors.yml
- group: build
  href: https://artifacts.apis.io/nexusquantum-legal/packages/nexusquantum-legal-packages.yml
  title: ''
  type: Packages
  url: packages/nexusquantum-legal-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexusquantum.legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://legal.nexusquantum.legal/register
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@nexus-legal/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexusquantum.legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nexusquantum.legal/legal/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://nexusquantum.legal/developers
- group: auth
  href: https://artifacts.apis.io/nexusquantum-legal/authentication/nexusquantum-legal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexusquantum-legal-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nexusquantum-legal/security/nexusquantum-legal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nexusquantum-legal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nexusquantum-legal/security/nexusquantum-legal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nexusquantum-legal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nexusquantum-legal/security/nexusquantum-legal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexusquantum-legal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexusquantum.legal/
created: '2026-11-19'
description: 'Quantum Nexus Ventures builds sovereign, EU-hosted AI for regulated legal and financial work: verifiable citation-fidelity, multi-jurisdiction legal corpora, and auditable, human-in-the-loop decision support. It offers Nexus Legal, Nexus Finance and Grundnorm products, serving 60 jurisdictions across Latin America, Europe, Asia-Pacific and Africa, plus the EU layer. Founded in 2024 in Dubai, the company focuses on RegTech, AML screening, and AI governance.'
image: https://nexusquantum.legal/brand/og-card.jpg
json_schemas:
- name: AnalyzeRequest
  property_count: 10
  slug: nexusquantum-legal-analyze-request
- name: CitationVerificationSummary
  property_count: 8
  slug: nexusquantum-legal-citation-verification-summary
- name: LlmProvider
  property_count: 16
  slug: nexusquantum-legal-llm-provider
- name: LlmProviderSuitabilityReport
  property_count: 12
  slug: nexusquantum-legal-llm-provider-suitability-report
- name: VerificacionResponse
  property_count: 18
  slug: nexusquantum-legal-verificacion-response
- name: VerificacionResult
  property_count: 18
  slug: nexusquantum-legal-verificacion-result
jsonld:
- class_count: 64
  name: Nexusquantum Legal Context
  property_count: 262
  slug: nexusquantum-legal-context
layout: provider
modified: '2026-11-19'
name: Quantum Nexus
nav: Providers
network: true
overview: 'Quantum Nexus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Account API, Admin (scope: admin) API, Analysis API, and 33 more. Tagged areas include Legal AI, RegTech, Artificial Intelligence, Finance, and Dubai.


  The Quantum Nexus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Quantum Nexus'' developer surface includes signup flow, pricing, API reference, authentication, and 29 more developer resources.'
plans:
- name: Quantum Nexus Plans Pricing
  plan_count: 4
  slug: nexusquantum-legal-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Quantum Nexus API Rules
  rule_count: 66
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 16
  slug: nexusquantum-legal-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.12
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 27.3
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Quantum Nexus Authentication
  slug: nexusquantum-legal-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Quantum Nexus Domain Security
  slug: nexusquantum-legal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Quantum Nexus Vulnerability Disclosure
  slug: nexusquantum-legal-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Quantum Nexus Trust Center
  slug: nexusquantum-legal-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: nexusquantum-legal-async-job
  slug: nexusquantum-legal-async-job
  url: https://artifacts.apis.io/nexusquantum-legal/skills/nexusquantum-legal-async-job.md
- name: nexusquantum-legal-create-organization-with-subkey
  slug: nexusquantum-legal-create-organization-with-subkey
  url: https://artifacts.apis.io/nexusquantum-legal/skills/nexusquantum-legal-create-organization-with-subkey.md
- name: nexusquantum-legal-sandbox-analyze
  slug: nexusquantum-legal-sandbox-analyze
  url: https://artifacts.apis.io/nexusquantum-legal/skills/nexusquantum-legal-sandbox-analyze.md
- name: nexusquantum-legal-set-enforcement-policy
  slug: nexusquantum-legal-set-enforcement-policy
  url: https://artifacts.apis.io/nexusquantum-legal/skills/nexusquantum-legal-set-enforcement-policy.md
slug: nexusquantum-legal
tags:
- Legal AI
- RegTech
- Artificial Intelligence
- Finance
- Dubai
website: https://nexusquantum.legal/
---
