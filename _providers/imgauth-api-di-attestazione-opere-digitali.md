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
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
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
  score: 40.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted, zero-install MCP server (Streamable HTTP, protocol 2025-06-18) exposing the attestation service to MCP-capable agents. The eight tools were read live from tools/list on 2026-08-11: service_sta'
  name: imgauth Remote MCP Server
  slug: imgauth-remote-mcp-server
- baseURL: https://imgauth.spaziogenesi.org
  baseurl_source: declared
  description: The Agent API from imgauth — API di attestazione opere digitali — 4 operation(s) for agent.
  name: imgauth — API di attestazione opere digitali Agent API
  phrasing_intents:
  - id: postApiAgentAuthorize
    intent: Start a device-flow authorization for an agent
    question: How does an AI agent or MCP client get authorized to attest works on my behalf?
  - id: getAgentAuthorize
    intent: Open the human approval page for an agent
    question: Where does a person go to approve an agent's device-flow code?
  - id: postApiAgentApprove
    intent: Approve an agent's device-flow request
    question: What happens after I pass the Turnstile check on the agent approval page?
  - id: getApiAgentToken
    intent: Poll for an agent's session token
    question: How does my agent find out whether the human approved its request?
  phrasing_ops: 4
  slug: imgauth-api-di-attestazione-opere-digitali-agent-api
- baseURL: https://imgauth.spaziogenesi.org
  baseurl_source: declared
  description: The Badge API from imgauth — API di attestazione opere digitali — 2 operation(s) for badge.
  name: imgauth — API di attestazione opere digitali Badge API
  phrasing_intents:
  - id: getApiBadge
    intent: Get an embeddable attested-work badge
    question: Can I embed a badge on my site showing a work is attested?
  - id: getApiBadgeIntegration
    intent: Get a partner integration badge
    question: How can a partner show a 'works with Attestazione Spazio Genesi' badge?
  phrasing_ops: 2
  slug: imgauth-api-di-attestazione-opere-digitali-badge-api
- baseURL: https://imgauth.spaziogenesi.org
  baseurl_source: declared
  description: The C API from imgauth — API di attestazione opere digitali — 1 operation(s) for c.
  name: imgauth — API di attestazione opere digitali C API
  phrasing_intents:
  - id: getCByHash
    intent: Open a work's public online certificate
    question: Where can someone view a public, verifiable certificate for an attested work?
  phrasing_ops: 1
  slug: imgauth-api-di-attestazione-opere-digitali-c-api
- baseURL: https://imgauth.spaziogenesi.org
  baseurl_source: declared
  description: The Cert API from imgauth — API di attestazione opere digitali — 1 operation(s) for cert.
  name: imgauth — API di attestazione opere digitali Cert API
  phrasing_intents:
  - id: getApiCert
    intent: Recover a lost certificate PDF
    question: I lost my attestation certificate PDF — can I download it again?
  phrasing_ops: 1
  slug: imgauth-api-di-attestazione-opere-digitali-cert-api
- baseURL: https://imgauth.spaziogenesi.org
  baseurl_source: declared
  description: The Cert Pdf API from imgauth — API di attestazione opere digitali — 1 operation(s) for cert pdf.
  name: imgauth — API di attestazione opere digitali Cert Pdf API
  phrasing_intents:
  - id: postApiCertPdf
    intent: Generate a signed certificate PDF
    question: How do I turn an attestation result into a signed PDF certificate?
  phrasing_ops: 1
  slug: imgauth-api-di-attestazione-opere-digitali-cert-pdf-api
- baseURL: https://imgauth.spaziogenesi.org
  baseurl_source: declared
  description: The Hash API from imgauth — API di attestazione opere digitali — 1 operation(s) for hash.
  name: imgauth — API di attestazione opere digitali Hash API
  phrasing_intents:
  - id: postApiHash
    intent: Attest a SHA-256 fingerprint of a work
    question: How do I timestamp proof that my digital artwork existed, without uploading it?
  phrasing_ops: 1
  slug: imgauth-api-di-attestazione-opere-digitali-hash-api
- baseURL: https://imgauth.spaziogenesi.org
  baseurl_source: declared
  conformant_ops: 0
  description: The Health Log API from imgauth — API di attestazione opere digitali — 1 operation(s) for health log.
  name: imgauth — API di attestazione opere digitali Health Log API
  phrasing_intents:
  - id: getApiHealthLog
    intent: List fine-grained health events for a day
    question: What errors or slowdowns did the attestation service have on a given day?
  phrasing_ops: 1
  slug: imgauth-api-di-attestazione-opere-digitali-health-log-api
- baseURL: https://imgauth.spaziogenesi.org
  baseurl_source: declared
  conformant_ops: 0
  description: The Integrations API from imgauth — API di attestazione opere digitali — 1 operation(s) for integrations.
  name: imgauth — API di attestazione opere digitali Integrations API
  phrasing_intents:
  - id: getApiIntegrations
    intent: List approved partner integrations
    question: Which third-party tools are approved integrations for attestation?
  phrasing_ops: 1
  slug: imgauth-api-di-attestazione-opere-digitali-integrations-api
- baseURL: https://imgauth.spaziogenesi.org
  baseurl_source: declared
  description: The Integrazioni API from imgauth — API di attestazione opere digitali — 1 operation(s) for integrazioni.
  name: imgauth — API di attestazione opere digitali Integrazioni API
  phrasing_intents:
  - id: getIntegrazioniLogoById
    intent: Get an approved integration's logo
    question: How do I display a partner integration's logo?
  phrasing_ops: 1
  slug: imgauth-api-di-attestazione-opere-digitali-integrazioni-api
- baseURL: https://imgauth.spaziogenesi.org
  baseurl_source: declared
  description: The Ots API from imgauth — API di attestazione opere digitali — 1 operation(s) for ots.
  name: imgauth — API di attestazione opere digitali Ots API
  phrasing_intents:
  - id: getApiOts
    intent: Get the OpenTimestamps Bitcoin proof
    question: Can I get a Bitcoin-anchored proof for my attested work?
  phrasing_ops: 1
  slug: imgauth-api-di-attestazione-opere-digitali-ots-api
- baseURL: https://imgauth.spaziogenesi.org
  baseurl_source: declared
  conformant_ops: 1
  description: The Ping API from imgauth — API di attestazione opere digitali — 1 operation(s) for ping.
  name: imgauth — API di attestazione opere digitali Ping API
  phrasing_intents:
  - id: getPing
    intent: Check the service is up and its version
    question: Is the attestation Worker responding right now?
  phrasing_ops: 1
  slug: imgauth-api-di-attestazione-opere-digitali-ping-api
- baseURL: https://imgauth.spaziogenesi.org
  baseurl_source: declared
  conformant_ops: 1
  description: The Status API from imgauth — API di attestazione opere digitali — 1 operation(s) for status.
  name: imgauth — API di attestazione opere digitali Status API
  phrasing_intents:
  - id: getApiStatus
    intent: Get current status of each service component
    question: Are the archive, signer and anchoring components all working?
  phrasing_ops: 1
  slug: imgauth-api-di-attestazione-opere-digitali-status-api
- baseURL: https://imgauth.spaziogenesi.org
  baseurl_source: declared
  conformant_ops: 1
  description: The Status History API from imgauth — API di attestazione opere digitali — 1 operation(s) for status history.
  name: imgauth — API di attestazione opere digitali Status History API
  phrasing_intents:
  - id: getApiStatusHistory
    intent: Get 90-day status history by component
    question: What has the uptime of each component been over the last 90 days?
  phrasing_ops: 1
  slug: imgauth-api-di-attestazione-opere-digitali-status-history-api
- baseURL: https://imgauth.spaziogenesi.org
  baseurl_source: declared
  description: The Verify API from imgauth — API di attestazione opere digitali — 1 operation(s) for verify.
  name: imgauth — API di attestazione opere digitali Verify API
  phrasing_intents:
  - id: postApiVerify
    intent: Verify an attestation's hash and HMAC signature
    question: How do I check that a certificate really matches my original file?
  phrasing_ops: 1
  slug: imgauth-api-di-attestazione-opere-digitali-verify-api
artifact_total: 28
collections:
- collection_type: open
  name: imgauth — API di attestazione opere digitali
  slug: open-imgauth-api-di-attestazione-opere-digitali-openapi-original
common:
- group: other
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/capabilities/imgauth-api-di-attestazione-opere-digitali-capability-edges.yml
  title: imgauth — API di attestazione opere digitali Business Capability Map
  type: CapabilityMap
  url: capabilities/imgauth-api-di-attestazione-opere-digitali-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://spaziogenesi.org/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://spaziogenesi.org/news/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.spaziogenesi.org/
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/SPAZIO-GENESI/imgauth/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/overlays/imgauth-api-di-attestazione-opere-digitali-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/imgauth-api-di-attestazione-opere-digitali-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/security/imgauth-api-di-attestazione-opere-digitali-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/imgauth-api-di-attestazione-opere-digitali-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/security/imgauth-api-di-attestazione-opere-digitali-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/imgauth-api-di-attestazione-opere-digitali-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/security/imgauth-api-di-attestazione-opere-digitali-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imgauth-api-di-attestazione-opere-digitali-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/authentication/imgauth-api-di-attestazione-opere-digitali-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imgauth-api-di-attestazione-opere-digitali-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://attestazione.spaziogenesi.org/en/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://attestazione.spaziogenesi.org/en/developer/
- group: docs
  title: ''
  type: APIReference
  url: https://attestazione.spaziogenesi.org/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://attestazione.spaziogenesi.org/en/developer/keys/
- group: start
  title: ''
  type: SignUp
  url: https://attestazione.spaziogenesi.org/en/developer/keys/
- group: commercial
  title: ''
  type: Pricing
  url: https://attestazione.spaziogenesi.org/professionale/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://attestazione.spaziogenesi.org/en/condizioni/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://attestazione.spaziogenesi.org/en/privacy.html
- group: operate
  title: ''
  type: Support
  url: mailto:it@spaziogenesi.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SPAZIO-GENESI
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/SPAZIO-GENESI/imgauth
- group: agent
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/well-known/imgauth-api-di-attestazione-opere-digitali-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imgauth-api-di-attestazione-opere-digitali-well-known.yml
- group: auth
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/well-known/imgauth-api-di-attestazione-opere-digitali-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/imgauth-api-di-attestazione-opere-digitali-security.txt
- group: auth
  title: ''
  type: Security
  url: https://attestazione.spaziogenesi.org/sicurezza/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.spaziogenesi.org/
- group: build
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/packages/imgauth-api-di-attestazione-opere-digitali-packages.yml
  title: ''
  type: Packages
  url: packages/imgauth-api-di-attestazione-opere-digitali-packages.yml
- group: build
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/packages/imgauth-api-di-attestazione-opere-digitali-packages.yml
  title: ''
  type: SDKs
  url: packages/imgauth-api-di-attestazione-opere-digitali-packages.yml
- group: build
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/cli/imgauth-api-di-attestazione-opere-digitali-cli.yml
  title: ''
  type: CLI
  url: cli/imgauth-api-di-attestazione-opere-digitali-cli.yml
- group: design
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/components/imgauth-api-di-attestazione-opere-digitali-components.yml
  title: ''
  type: Components
  url: components/imgauth-api-di-attestazione-opere-digitali-components.yml
- group: agent
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/llms/imgauth-api-di-attestazione-opere-digitali-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imgauth-api-di-attestazione-opere-digitali-llms.txt
- group: design
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/conformance/imgauth-api-di-attestazione-opere-digitali-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imgauth-api-di-attestazione-opere-digitali-conformance.yml
- group: design
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/errors/imgauth-api-di-attestazione-opere-digitali-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/imgauth-api-di-attestazione-opere-digitali-problem-types.yml
- group: design
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/lifecycle/imgauth-api-di-attestazione-opere-digitali-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/imgauth-api-di-attestazione-opere-digitali-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://attestazione.spaziogenesi.org/status/
- group: operate
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/changelog/imgauth-api-di-attestazione-opere-digitali-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/imgauth-api-di-attestazione-opere-digitali-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://attestazione.spaziogenesi.org/changelog/
- group: design
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/conventions/imgauth-api-di-attestazione-opere-digitali-conventions.yml
  title: ''
  type: Conventions
  url: conventions/imgauth-api-di-attestazione-opere-digitali-conventions.yml
- group: design
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/data-model/imgauth-api-di-attestazione-opere-digitali-data-model.yml
  title: ''
  type: DataModel
  url: data-model/imgauth-api-di-attestazione-opere-digitali-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/plans/imgauth-api-di-attestazione-opere-digitali-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imgauth-api-di-attestazione-opere-digitali-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/rate-limits/imgauth-api-di-attestazione-opere-digitali-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/imgauth-api-di-attestazione-opere-digitali-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/terms/imgauth-api-di-attestazione-opere-digitali-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/imgauth-api-di-attestazione-opere-digitali-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/privacy/imgauth-api-di-attestazione-opere-digitali-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/imgauth-api-di-attestazione-opere-digitali-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/eligibility/imgauth-api-di-attestazione-opere-digitali-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/imgauth-api-di-attestazione-opere-digitali-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/ai-preferences/imgauth-api-di-attestazione-opere-digitali-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/imgauth-api-di-attestazione-opere-digitali-ai-preferences.yml
created: '2026-07-19'
description: Digital-work attestation and proof-of-existence service operated by Spazio Genesi ETS, an Italian non-profit (third-sector entity). The client computes a SHA-256 fingerprint locally and sends only the 64-hex hash — file bytes never leave the device. The service binds that fingerprint to a signed server-side timestamp (HMAC), issues a PAdES B-LT signed PDF certificate carrying an RFC 3161 timestamp from an Adobe AATL-recognised TSA, and anchors the fingerprint in Bitcoin through OpenTimestamps across four independent calendars. Verification is free and unlimited for anyone, and the proof of existence never expires. Exposes an 18-operation public REST API (OpenAPI 3.0.3, served at the API host root), a hosted zero-install remote MCP server whose eight tools answer tools/list anonymously, an sg-attest CLI, a GitHub Action, embeddable SVG badges and three CORS-open public status endpoints. The API contract is in Italian by design. Positioned explicitly as a NON-QUALIFIED attestation
  under eIDAS 2.0.
finops:
- has_sources: true
  method: derived
  name: imgauth — API di attestazione opere digitali Finops
  primary_unit: subscription
  service_category: ''
  slug: imgauth-api-di-attestazione-opere-digitali-finops
  template: false
image: https://attestazione.spaziogenesi.org/og.png
layout: provider
mcp_servers:
- description: ''
  name: imgauth — API di attestazione opere digitali MCP Server
  slug: mcp
modified: '2026-10-06'
name: imgauth — API di attestazione opere digitali
nav: Providers
network: true
overview: 'imgauth — API di attestazione opere digitali publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Agent API, Badge API, C API, and 12 more. Tagged areas include digital notarization, Timestamping, Proof of Existence, Content Authenticity, and Provenance.


  The imgauth — API di attestazione opere digitali catalog on APIs.io includes 1 Spectral governance ruleset.


  imgauth — API di attestazione opere digitali''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, signup flow, pricing, and 38 more developer resources.'
plans:
- name: imgauth — API di attestazione opere digitali Plans Pricing
  plan_count: 4
  slug: imgauth-api-di-attestazione-opere-digitali-plans-pricing
- name: imgauth — API di attestazione opere digitali Price Estimates
  plan_count: 0
  slug: imgauth-api-di-attestazione-opere-digitali-price-estimates
random_paper: 20
rate_limits:
- limit_count: 3
  name: imgauth — API di attestazione opere digitali Rate Limits
  slug: imgauth-api-di-attestazione-opere-digitali-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: imgauth — API di attestazione opere digitali API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 3
  slug: imgauth-api-di-attestazione-opere-digitali-rules
score:
  band: exemplar
  composite: 70.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 15.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.33
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 57.9
    developer_ergonomics: 73.8
    discoverability: 68.3
    operational_transparency: 71.4
  previous_composite: 70.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/imgauth-api-di-attestazione-opere-digitali/imgauth-api-di-attestazione-opere-digitali-2026-08-17T080953.png
security:
- kind: authentication
  name: imgauth — API di attestazione opere digitali Authentication
  slug: imgauth-api-di-attestazione-opere-digitali-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: imgauth — API di attestazione opere digitali Domain Security
  slug: imgauth-api-di-attestazione-opere-digitali-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: imgauth — API di attestazione opere digitali Vulnerability Disclosure
  slug: imgauth-api-di-attestazione-opere-digitali-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: imgauth — API di attestazione opere digitali Trust Center
  slug: imgauth-api-di-attestazione-opere-digitali-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: Attest a digital work and issue its certificate
  slug: imgauth-api-di-attestazione-opere-digitali-attest-a-work
  url: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/skills/imgauth-api-di-attestazione-opere-digitali-attest-a-work.md
- name: Verify an attested work and its Bitcoin anchor
  slug: imgauth-api-di-attestazione-opere-digitali-verify-a-work
  url: https://artifacts.apis.io/imgauth-api-di-attestazione-opere-digitali/skills/imgauth-api-di-attestazione-opere-digitali-verify-a-work.md
slug: imgauth-api-di-attestazione-opere-digitali
tags:
- digital notarization
- Timestamping
- Proof of Existence
- Content Authenticity
- Provenance
- Copyright
- IP protection
- Blockchain
- Bitcoin
- Open Timestamps
- Security
- Documents
- E-Signature
- MCP
website: https://www.spaziogenesi.org/
---
