---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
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
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 3
  name: Strac Agentic Access
  operation_count: 56
  slug: strac-agentic-access
  summary_line: 56 operations · 33 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: Remote Model Context Protocol server exposing Strac Comply compliance data and write-back actions as JSON-RPC tools, with OAuth 2.1 + PKCE sign-in. A separate auditor MCP server serves external audito
  name: Strac Comply MCP Server
  slug: strac-comply-mcp
- baseURL: https://api.live.tokenidvault.com
  baseurl_source: declared
  description: 'Anonymize sensitive data elements from text and documents. Sensitive data elements include credentials like api keys or passwords, social security numbers, national ids, credit card numbers, name and '
  name: Strac Anonymize API
  slug: strac-anonymize-api
- baseURL: https://comply.strac.io
  baseurl_source: declared
  description: The Audit log API from Strac, for audit log.
  name: Strac Audit log API
  slug: strac-audit-log-api
- baseURL: https://comply.strac.io
  baseurl_source: declared
  description: The Audits API from Strac, for audits.
  name: Strac Audits API
  slug: strac-audits-api
- baseURL: https://comply.strac.io
  baseurl_source: declared
  description: The Controls API from Strac, for controls.
  name: Strac Controls API
  slug: strac-controls-api
- baseURL: https://api.live.tokenidvault.com
  baseurl_source: declared
  description: Data Security Risks across all integrated applications. Query and retrieve detailed risk reports with comprehensive filtering options, statistics, and policy information for data loss prevention and c
  name: Strac Data Security Risk API
  slug: strac-data-security-risk-api
- baseURL: https://api.live.tokenidvault.com
  baseurl_source: declared
  description: Detect sensitive data elements from text and documents. Sensitive data elements include credentials like api keys or passwords, social security numbers, national ids, credit card numbers, name and pho
  name: Strac Detect API
  slug: strac-detect-api
- baseURL: https://api.live.tokenidvault.com
  baseurl_source: declared
  description: Sensitive document that you can upload, redact, or download. Examples include an identity document like a driver's licenses or passport, tax documents, medical records, and employment verification doc
  name: Strac Document API
  slug: strac-document-api
- baseURL: https://comply.strac.io
  baseurl_source: declared
  description: The Documents API from Strac, for documents.
  name: Strac Documents API
  slug: strac-documents-api
- baseURL: https://comply.strac.io
  baseurl_source: declared
  description: The Frameworks API from Strac, for frameworks.
  name: Strac Frameworks API
  slug: strac-frameworks-api
- baseURL: https://comply.strac.io
  baseurl_source: declared
  description: The Personnel API from Strac, for personnel.
  name: Strac Personnel API
  slug: strac-personnel-api
- baseURL: https://comply.strac.io
  baseurl_source: declared
  description: The Policies API from Strac, for policies.
  name: Strac Policies API
  slug: strac-policies-api
- baseURL: https://api.live.tokenidvault.com
  baseurl_source: declared
  description: Securely offload movement of sensitive data to third-party (outbound), end-users (inbound) or your servers (webhook).
  name: Strac Proxy API
  slug: strac-proxy-api
- baseURL: https://api.live.tokenidvault.com
  baseurl_source: declared
  description: Redact (a.k.a Mask) sensitive data elements from text and documents. Sensitive data elements include credentials like api keys or passwords, social security numbers, national ids, credit card numbers,
  name: Strac Redact API
  slug: strac-redact-api
- baseURL: https://api.live.tokenidvault.com
  baseurl_source: declared
  description: The SFTP Proxy API from Strac, for sftp proxy.
  name: Strac SFTP Proxy API
  slug: strac-sftp-proxy-api
- baseURL: https://comply.strac.io
  baseurl_source: declared
  description: The Tests API from Strac, for tests.
  name: Strac Tests API
  slug: strac-tests-api
- baseURL: https://api.live.tokenidvault.com
  baseurl_source: declared
  description: Sensitive data elements that you can create, search or detokenize. Examples include credentials like api keys or passwords, social security numbers, national ids, credit card numbers, name and phone n
  name: Strac Token API
  slug: strac-token-api
- baseURL: https://comply.strac.io
  baseurl_source: declared
  description: The Tokens API from Strac, for tokens.
  name: Strac Tokens API
  slug: strac-tokens-api
- baseURL: https://comply.strac.io
  baseurl_source: declared
  description: The Trust portal API from Strac, for trust portal.
  name: Strac Trust portal API
  slug: strac-trust-portal-api
artifact_total: 43
common:
- group: agent
  href: https://artifacts.apis.io/strac/mcp/strac-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/strac-mcp.yml
- group: build
  href: https://artifacts.apis.io/strac/integrations/strac-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/strac-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/strac/agentic-access/strac-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/strac-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/strac/rate-limits/strac-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/strac-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/strac/plans/strac-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/strac-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/strac/rules/strac-rules.yml
  title: ''
  type: Spectral
  url: rules/strac-rules.yml
- group: design
  href: https://artifacts.apis.io/strac/json-ld/strac-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/strac-context.jsonld
- group: design
  href: https://artifacts.apis.io/strac/vocabulary/strac-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/strac-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/strac/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/strac/data-model/strac-data-model.yml
  title: ''
  type: DataModel
  url: data-model/strac-data-model.yml
- group: design
  href: https://artifacts.apis.io/strac/components/strac-components.yml
  title: ''
  type: Components
  url: components/strac-components.yml
- group: design
  href: https://artifacts.apis.io/strac/conventions/strac-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/strac-conventions.yml
- group: design
  href: https://artifacts.apis.io/strac/conventions/strac-conventions.yml
  title: ''
  type: Conventions
  url: conventions/strac-conventions.yml
- group: start
  href: https://artifacts.apis.io/strac/sandbox/strac-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/strac-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/strac/security/strac-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/strac-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/strac/scopes/strac-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/strac-scopes.yml
- group: design
  href: https://artifacts.apis.io/strac/lifecycle/strac-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/strac-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/strac/errors/strac-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/strac-error-codes.yml
- group: design
  href: https://artifacts.apis.io/strac/errors/strac-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/strac-problem-types.yml
- group: design
  href: https://artifacts.apis.io/strac/conformance/strac-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strac-conformance.yml
- group: agent
  href: https://artifacts.apis.io/strac/llms/strac-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strac-llms.txt
- group: build
  href: https://artifacts.apis.io/strac/mcp/strac-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/strac-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/strac/well-known/strac-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strac-well-known.yml
- group: other
  href: https://artifacts.apis.io/strac/hosts/strac-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/strac-hosts.yml
- group: other
  href: https://artifacts.apis.io/strac/vendors/strac-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/strac-vendors.yml
- group: build
  href: https://artifacts.apis.io/strac/packages/strac-packages.yml
  title: ''
  type: SDKs
  url: packages/strac-packages.yml
- group: build
  href: https://artifacts.apis.io/strac/packages/strac-packages.yml
  title: ''
  type: Packages
  url: packages/strac-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.strac.io/team/hans
- group: auth
  href: https://artifacts.apis.io/strac/authentication/strac-authentication.yml
  title: ''
  type: Authentication
  url: authentication/strac-authentication.yml
- group: auth
  href: https://artifacts.apis.io/strac/security/strac-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/strac-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/strac/security/strac-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strac-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.strac.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.strac.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.strac.io/
- group: docs
  title: ''
  type: Documentation
  url: https://comply.strac.io/docs
- group: company
  title: ''
  type: Blog
  url: https://www.strac.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.strac.io/pricing
- group: start
  title: ''
  type: Login
  url: https://www.strac.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.strac.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.strac.io/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.strac.io/integrations
- group: operate
  title: ''
  type: Contact
  url: https://www.strac.io/contact
- group: other
  title: ''
  type: Subprocessors
  url: https://comply.strac.io/legal/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://comply.strac.io/legal/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://comply.strac.io/legal/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://comply.strac.io/legal/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.strac.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/strac-io
- group: start
  title: ''
  type: SignUp
  url: https://comply.strac.io/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://status.strac.io/
created: '2026-12-23'
description: Strac (Y Combinator backed) is an AI security and data security company offering data loss prevention (DLP), data security posture management (DSPM), shadow-AI and AI agent security, and the Strac Comply compliance automation platform. Developers can detect, redact and tokenize PII, PHI and PCI data through the Strac DLP API (sandbox at api.test.tokenidvault.com, live at api.live.tokenidvault.com, X-Api-Key authentication), and read and write compliance posture -- controls, policies, documents, audits, tests and personnel -- through the PAT-authenticated Strac Comply REST API and its remote OAuth MCP server at mcp.comply.strac.io.
image: https://cdn.prod.website-files.com/61b258bb599d177e751d9288/6b08b6fcd2b0ae6c945d7fd6_og-strac-ai-security-data-security.jpg
json_schemas:
- name: DetectDocumentOutput
  property_count: 1
  slug: strac-detect-document-output
- name: DetokenizeTokensBatchOutput
  property_count: 1
  slug: strac-detokenize-tokens-batch-output
- name: GetAnonymizeGoogleSheetsJobsOutput
  property_count: 1
  slug: strac-get-anonymize-google-sheets-jobs-output
- name: RedactTextOutput
  property_count: 2
  slug: strac-redact-text-output
- name: RiskBulkActionJob
  property_count: 11
  slug: strac-risk-bulk-action-job
- name: Slack record
  property_count: 36
  slug: strac-slack-risk-record
jsonld:
- class_count: 54
  name: Strac Context
  property_count: 80
  slug: strac-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.comply.strac.io over streamable HTTP requiring OAuth; 145 tools listed.
  name: Strac Comply MCP Server
  slug: strac-comply
- description: MCP server requiring an API key; 5 tools listed.
  name: Strac MCP DLP
  slug: strac-mcp-dlp
modified: '2026-12-24'
name: Strac
nav: Providers
network: true
overview: 'Strac publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Anonymize API, Audit log API, Audits API, and 16 more. Tagged areas include Company, Data Loss Prevention, Data Security, Tokenization, and Redaction.


  The Strac catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Strac''s developer surface includes sandbox, authentication, documentation, API reference, engineering blog, pricing, signup flow, and 43 more developer resources.'
plans:
- name: Strac Plans Pricing
  plan_count: 5
  slug: strac-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Strac Rate Limits
  slug: strac-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Strac API Rules
  rule_count: 53
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 10
  slug: strac-rules
scopes:
- name: Strac Scopes
  scope_count: 23
  slug: strac-scopes
  summary_line: 23 scopes
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.7
      facet: regulatory
      mean: 15.1
      score: 59.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.87
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.4
    developer_ergonomics: 45.9
    discoverability: 76.7
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 55.6
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 59.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Strac Authentication
  slug: strac-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Strac Domain Security
  slug: strac-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Strac Vulnerability Disclosure
  slug: strac-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 7
skills:
- name: strac-check-compliance-readiness
  slug: strac-check-compliance-readiness
  url: https://artifacts.apis.io/strac/skills/strac-check-compliance-readiness.md
- name: strac-publish-document-version
  slug: strac-publish-document-version
  url: https://artifacts.apis.io/strac/skills/strac-publish-document-version.md
- name: strac-publish-policy-evidence
  slug: strac-publish-policy-evidence
  url: https://artifacts.apis.io/strac/skills/strac-publish-policy-evidence.md
- name: strac-redact-sensitive-text
  slug: strac-redact-sensitive-text
  url: https://artifacts.apis.io/strac/skills/strac-redact-sensitive-text.md
- name: strac-tokenize-pii
  slug: strac-tokenize-pii
  url: https://artifacts.apis.io/strac/skills/strac-tokenize-pii.md
- name: strac-upload-and-approve-policy-version
  slug: strac-upload-and-approve-policy-version
  url: https://artifacts.apis.io/strac/skills/strac-upload-and-approve-policy-version.md
- name: strac-upload-get-delete-document
  slug: strac-upload-get-delete-document
  url: https://artifacts.apis.io/strac/skills/strac-upload-get-delete-document.md
slug: strac
tags:
- Company
- Data Loss Prevention
- Data Security
- Tokenization
- Redaction
- PII
- Compliance
- SOC 2
- AI Security
- MCP
website: https://www.strac.io/
---
