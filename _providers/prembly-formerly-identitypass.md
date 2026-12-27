---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 195
  human_in_the_loop: 1
  name: Prembly Agentic Access
  operation_count: 245
  slug: prembly-formerly-identitypass-agentic-access
  summary_line: 245 operations · 195 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Prembly hosts a remote Model Context Protocol server that connects AI assistants such as Claude, Claude Code or Cursor to a Prembly organisation, with OAuth sign-in and per-area access permissions (id
  name: Prembly MCP Server
  slug: prembly-mcp-server
- baseURL: https://api.prembly.com
  baseurl_source: declared
  description: Anti-Money Laundering screening against global sanctions lists, PEP databases, and adverse media. Supports individual and business entity screening.
  name: Prembly AML and PEP Screening API
  slug: prembly-formerly-identitypass-aml-and-pep-screening-api
- baseURL: https://api.prembly.com
  baseurl_source: declared
  description: Configure and run background checks for candidates. Overview endpoints for check types, activations, and account-level settings.
  name: Prembly Background Checks API
  slug: prembly-formerly-identitypass-background-checks-api
- baseURL: https://api.prembly.com
  baseurl_source: declared
  description: Push customer profile data into Customer 360 — individual or business records, single or bulk, with configurable conflict handling for idempotent sync from your systems via API key.
  name: Prembly Customer 360 API
  slug: prembly-formerly-identitypass-customer-360-api
- baseURL: https://api.prembly.com
  baseurl_source: declared
  description: Fraud scan services covering face comparison, ID document scanning, liveness detection, and vector-database searches.
  name: Prembly Fraud Lens API
  slug: prembly-formerly-identitypass-fraud-lens-api
- baseURL: https://api.prembly.com
  baseurl_source: declared
  description: Verify identities using BVN, NIN, Passport, Driver's License, and other document types. Each verification checks a specific identity document and returns structured data.
  name: Prembly Identity Verification API
  slug: prembly-formerly-identitypass-identity-verification-api
- baseURL: https://api.prembly.com
  baseurl_source: declared
  description: Drop-in verification you embed rather than call directly. Create a shareable link or widget, hand it to the person being verified, and read the session back when they are done.
  name: Prembly SD Ks and Plugins API
  slug: prembly-formerly-identitypass-sd-ks-and-plugins-api
- baseURL: https://api.prembly.com
  baseurl_source: declared
  description: Screen transactions and entities against custom rules and sanction lists.
  name: Prembly Transaction Screening API
  slug: prembly-formerly-identitypass-transaction-screening-api
- baseURL: https://api.prembly.com
  baseurl_source: declared
  description: Verification request history and detailed reports. Includes the generic verification dispatcher and status endpoints.
  name: Prembly Verification Logs API
  slug: prembly-formerly-identitypass-verification-logs-api
- baseURL: https://api.prembly.com
  baseurl_source: declared
  description: The wallet that billable calls debit. Verification, screening and background checks all draw from it, so a `402` on any of those means the balance is below that service's price. Read-only over the API
  name: Prembly Wallet API
  slug: prembly-formerly-identitypass-wallet-api
- baseURL: https://api.prembly.com
  baseurl_source: declared
  description: 'Start one of your workflows from your server and read the result. A run finishes in the background: start it, poll it until it is no longer `in_progress`, then fetch its report. Runs are billed, so th'
  name: Prembly Workflows API
  slug: prembly-formerly-identitypass-workflows-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/prembly-formerly-identitypass/mcp/prembly-formerly-identitypass-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prembly-formerly-identitypass-mcp.yml
- group: agent
  href: https://artifacts.apis.io/prembly-formerly-identitypass/agentic-access/prembly-formerly-identitypass-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prembly-formerly-identitypass-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/prembly-formerly-identitypass/rate-limits/prembly-formerly-identitypass-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prembly-formerly-identitypass-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prembly-formerly-identitypass/plans/prembly-formerly-identitypass-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prembly-formerly-identitypass-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prembly-formerly-identitypass/rules/prembly-formerly-identitypass-rules.yml
  title: ''
  type: Spectral
  url: rules/prembly-formerly-identitypass-rules.yml
- group: design
  href: https://artifacts.apis.io/prembly-formerly-identitypass/json-ld/prembly-formerly-identitypass-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prembly-formerly-identitypass-context.jsonld
- group: design
  href: https://artifacts.apis.io/prembly-formerly-identitypass/vocabulary/prembly-formerly-identitypass-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prembly-formerly-identitypass-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prembly-formerly-identitypass/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prembly-formerly-identitypass/data-model/prembly-formerly-identitypass-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prembly-formerly-identitypass-data-model.yml
- group: design
  href: https://artifacts.apis.io/prembly-formerly-identitypass/components/prembly-formerly-identitypass-components.yml
  title: ''
  type: Components
  url: components/prembly-formerly-identitypass-components.yml
- group: operate
  href: https://artifacts.apis.io/prembly-formerly-identitypass/changelog/prembly-formerly-identitypass-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prembly-formerly-identitypass-changelog.yml
- group: design
  href: https://artifacts.apis.io/prembly-formerly-identitypass/conventions/prembly-formerly-identitypass-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prembly-formerly-identitypass-conventions.yml
- group: start
  href: https://artifacts.apis.io/prembly-formerly-identitypass/sandbox/prembly-formerly-identitypass-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/prembly-formerly-identitypass-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/prembly-formerly-identitypass/authentication/prembly-formerly-identitypass-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prembly-formerly-identitypass-authentication.yml
- group: operate
  href: https://artifacts.apis.io/prembly-formerly-identitypass/lifecycle/prembly-formerly-identitypass-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/prembly-formerly-identitypass-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prembly-formerly-identitypass/lifecycle/prembly-formerly-identitypass-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prembly-formerly-identitypass-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prembly-formerly-identitypass/errors/prembly-formerly-identitypass-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/prembly-formerly-identitypass-error-codes.yml
- group: design
  href: https://artifacts.apis.io/prembly-formerly-identitypass/errors/prembly-formerly-identitypass-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prembly-formerly-identitypass-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prembly-formerly-identitypass/conformance/prembly-formerly-identitypass-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prembly-formerly-identitypass-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prembly-formerly-identitypass/llms/prembly-formerly-identitypass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prembly-formerly-identitypass-llms.txt
- group: agent
  href: https://artifacts.apis.io/prembly-formerly-identitypass/well-known/prembly-formerly-identitypass-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prembly-formerly-identitypass-well-known.yml
- group: other
  href: https://artifacts.apis.io/prembly-formerly-identitypass/hosts/prembly-formerly-identitypass-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prembly-formerly-identitypass-hosts.yml
- group: build
  href: https://artifacts.apis.io/prembly-formerly-identitypass/packages/prembly-formerly-identitypass-packages.yml
  title: ''
  type: SDKs
  url: packages/prembly-formerly-identitypass-packages.yml
- group: build
  href: https://artifacts.apis.io/prembly-formerly-identitypass/packages/prembly-formerly-identitypass-packages.yml
  title: ''
  type: Packages
  url: packages/prembly-formerly-identitypass-packages.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://prembly.com/data-protection
- group: operate
  title: ''
  type: IncidentNotification
  url: https://prembly.com/data-protection
- group: company
  title: ''
  type: Website
  url: https://prembly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prembly.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.prembly.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://docs.prembly.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.prembly.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.prembly.com/changelog
- group: operate
  title: ''
  type: Support
  url: https://prembly.com/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://prembly.com/faqs
- group: company
  title: ''
  type: Blog
  url: https://blog.prembly.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://prembly.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.prembly.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.prembly.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prembly.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prembly.com/privacy
- group: company
  title: ''
  type: About
  url: https://prembly.com/about-us
- group: auth
  href: https://artifacts.apis.io/prembly-formerly-identitypass/security/prembly-formerly-identitypass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prembly-formerly-identitypass-domain-security.yml
created: '2026-12-23'
description: Prembly (formerly Identitypass, legal entity Prembly Limited) is a Y Combinator-backed identity verification and compliance company serving businesses across Africa and globally. Its External API at api.prembly.com verifies people and businesses against official sources (KYC/KYB for BVN, NIN, passports, driver's licences, business registries and phone/ID lookups across many countries), runs biometric face matching and liveness, AML/sanctions/PEP and adverse media screening, transaction monitoring, Fraud Lens fraud checks, background checks, Customer 360 profiles, workflows and wallet management, authenticated with an X-API-Key secret key. Prembly also ships web and mobile verification SDKs, signed webhooks, and a hosted remote MCP server.
image: https://prembly.com/images/seo-card.jpg
json_schemas:
- name: BGCTimelineEvent
  property_count: 15
  slug: prembly-formerly-identitypass-bgctimeline-event
- name: BGCTimelinePublic
  property_count: 11
  slug: prembly-formerly-identitypass-bgctimeline-public
- name: FraudScanLogDetail
  property_count: 27
  slug: prembly-formerly-identitypass-fraud-scan-log-detail
- name: ReportCustomization
  property_count: 32
  slug: prembly-formerly-identitypass-report-customization
- name: TMTransactionDetail
  property_count: 72
  slug: prembly-formerly-identitypass-tmtransaction-detail
- name: TMTransaction
  property_count: 44
  slug: prembly-formerly-identitypass-tmtransaction
jsonld:
- class_count: 70
  name: Prembly Formerly Identitypass Context
  property_count: 383
  slug: prembly-formerly-identitypass-context
layout: provider
mcp_servers:
- description: Prembly hosts a remote MCP server that connects AI assistants (Claude Desktop, Claude Code, Cursor and other MCP clients) to a Prembly organisation. The assistant may only use the areas switched on un
  name: Prembly MCP Server
  slug: prembly-mcp-server
modified: '2026-12-23'
name: Prembly
nav: Providers
network: true
overview: 'Prembly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including AML and PEP Screening API, Background Checks API, Customer 360 API, and 8 more. Tagged areas include Company, Identity Verification, KYC, KYB, and AML.


  The Prembly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Prembly''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 35 more developer resources.'
plans:
- name: Prembly Plans Pricing
  plan_count: 1
  slug: prembly-formerly-identitypass-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Prembly Rate Limits
  slug: prembly-formerly-identitypass-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Prembly API Rules
  rule_count: 60
  severity_counts:
    error: 45
    hint: 0
    info: 6
    warn: 9
  slug: prembly-formerly-identitypass-rules
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.1
      facet: regulatory
      mean: 17.9
      score: 25.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 58.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.98
  coverage:
    artifact_dirs: 28
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 70.0
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Prembly Authentication
  slug: prembly-formerly-identitypass-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Prembly Domain Security
  slug: prembly-formerly-identitypass-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: background-check
  slug: prembly-formerly-identitypass-background-check
  url: https://artifacts.apis.io/prembly-formerly-identitypass/skills/prembly-formerly-identitypass-background-check.md
- name: run-workflow-session
  slug: prembly-formerly-identitypass-run-workflow-session
  url: https://artifacts.apis.io/prembly-formerly-identitypass/skills/prembly-formerly-identitypass-run-workflow-session.md
- name: screen-aml-pep
  slug: prembly-formerly-identitypass-screen-aml-pep
  url: https://artifacts.apis.io/prembly-formerly-identitypass/skills/prembly-formerly-identitypass-screen-aml-pep.md
- name: screen-transfer
  slug: prembly-formerly-identitypass-screen-transfer
  url: https://artifacts.apis.io/prembly-formerly-identitypass/skills/prembly-formerly-identitypass-screen-transfer.md
- name: verify-nigerian-identity
  slug: prembly-formerly-identitypass-verify-nigerian-identity
  url: https://artifacts.apis.io/prembly-formerly-identitypass/skills/prembly-formerly-identitypass-verify-nigerian-identity.md
slug: prembly-formerly-identitypass
tags:
- Company
- Identity Verification
- KYC
- KYB
- AML
- Compliance
- Fraud Prevention
- Biometrics
- Background Checks
- Transaction Monitoring
- Africa
- MCP
website: https://prembly.com/
---
