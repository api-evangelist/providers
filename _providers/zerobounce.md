---
access_model:
  confidence: high
  label: Freemium self-service
  onboarding: unknown
  pricing: freemium
  public: true
  source:
  - https://www.zerobounce.net/pricing
  - https://www.zerobounce.net/members/createaccount
  - https://www.zerobounce.net/free-email-verifier
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ZeroBounce Agentic Access
  operation_count: 2
  slug: zerobounce-agentic-access
  summary_line: 2 operations
api_count: 2
apis:
- baseURL: https://api.zerobounce.net/v2
  baseurl_source: declared
  conformant_ops: 10
  description: ZeroBounce's main v2 REST API for real-time and batch email validation, credit balance, API usage, file submission and retrieval, email finder, domain search, activity data, list evaluation and AI sco
  name: ZeroBounce Email Validation API
  slug: email-validation-api
- description: 'US-region endpoint of the ZeroBounce v2 email validation API. Introduced October 2025 alongside the EU host so that, per ZeroBounce''s own documentation, "validations and other interactions only occur '
  name: ZeroBounce Email Validation API (US)
  slug: email-validation-api-us
- description: EU-region endpoint of the ZeroBounce v2 email validation API for customers requiring European data residency, where validations and interactions occur only within the European Union.
  name: ZeroBounce Email Validation API (EU)
  slug: email-validation-api-eu
- description: Asynchronous file-job surface for bulk email validation, bulk AI scoring, bulk email finder, bulk domain search, List Evaluator and Amazon S3 file operations. Runs on a separate, non-region-split host
  name: ZeroBounce Bulk API
  slug: bulk-api
- baseURL: https://members-api.zerobounce.net
  baseurl_source: declared
  description: Legacy two-operation single and batch validation surface on members-api.zerobounce.net, still described by the OpenAPI document ZeroBounce serves at https://www.zerobounce.net/.well-known/openapi.yaml
  name: ZeroBounce Validate Email Plugin API (legacy)
  phrasing_intents:
  - id: validate
    intent: Check whether a single email address is valid
    question: How do I check if one email address is real before I send to it?
  - id: validateBatch
    intent: Validate a list of email addresses in one request
    question: Is there a way to verify a whole list of email addresses at once?
  phrasing_ops: 2
  slug: zerobounce-validation-api
- description: Official ZeroBounce Model Context Protocol server. ZeroBounce hosts a remote server at https://mcp.zerobounce.net/mcp (Streamable HTTP, OAuth 2.1 with dynamic client registration, described by a publi
  name: ZeroBounce MCP Server
  slug: mcp
artifact_total: 35
asyncapis:
- description: ''
  name: Zerobounce Webhooks
  slug: zerobounce-webhooks
collections:
- collection_type: open
  name: ZeroBounce Validate Email plugin Validation API
  slug: open-zerobounce-validation-api
- collection_type: open
  name: ZeroBounce Validate Email plugin
  slug: open-zerobounce
common:
- group: start
  href: https://artifacts.apis.io/zerobounce/well-known/zerobounce-api-onboarding.json
  title: API Onboarding Descriptor (derived from a recorded agent onboarding, 2026-12-21)
  type: APIOnboarding
  url: well-known/zerobounce-api-onboarding.json
- group: auth
  title: Operation Certification (live-call conformance, 10 operations, 2026-12-21)
  type: Certification
  url: https://artifacts.apis.io/zerobounce/certification/status.yml
- group: design
  href: https://artifacts.apis.io/zerobounce/json-ld/zerobounce-agent-onboarding-howto.jsonld
  title: 'HowTo: validate an email address with ZeroBounce as an AI agent'
  type: JSONLD
  url: json-ld/zerobounce-agent-onboarding-howto.jsonld
- group: design
  href: https://artifacts.apis.io/zerobounce/json-ld/zerobounce-agent-onboarding-faq.jsonld
  title: 'FAQ: agent onboarding with ZeroBounce'
  type: JSONLD
  url: json-ld/zerobounce-agent-onboarding-faq.jsonld
- group: commercial
  href: https://artifacts.apis.io/zerobounce/finops/zerobounce-finops.yml
  title: ''
  type: FinOps
  url: finops/zerobounce-finops.yml
- group: design
  href: https://artifacts.apis.io/zerobounce/rules/zerobounce-rules.yml
  title: ''
  type: Spectral
  url: rules/zerobounce-rules.yml
- group: design
  href: https://artifacts.apis.io/zerobounce/json-ld/zerobounce-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zerobounce-context.jsonld
- group: design
  href: https://artifacts.apis.io/zerobounce/vocabulary/zerobounce-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zerobounce-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/zerobounce/lifecycle/zerobounce-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/zerobounce-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zerobounce/errors/zerobounce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zerobounce-problem-types.yml
- group: other
  href: https://artifacts.apis.io/zerobounce/hosts/zerobounce-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zerobounce-hosts.yml
- group: build
  href: https://artifacts.apis.io/zerobounce/integrations/zerobounce-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zerobounce-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zerobounce/vendors/zerobounce-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zerobounce-vendors.yml
- group: agent
  href: https://artifacts.apis.io/zerobounce/agentic-access/zerobounce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zerobounce-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zerobounce/security/zerobounce-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zerobounce-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zerobounce/security/zerobounce-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zerobounce-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zerobounce/security/zerobounce-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zerobounce-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zerobounce/security/zerobounce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zerobounce-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zerobounce/conformance/zerobounce-conformance.yml
  title: ''
  type: Compliance
  url: conformance/zerobounce-conformance.yml
- group: design
  href: https://artifacts.apis.io/zerobounce/conformance/zerobounce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zerobounce-conformance.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zerobounce-net
- group: company
  title: ''
  type: Website
  url: https://www.zerobounce.net
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zerobounce.net/apis
- group: docs
  title: ''
  type: Documentation
  url: https://www.zerobounce.net/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.zerobounce.net/docs/api-dashboard/api-endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zerobounce.net/docs/email-validation-api-quickstart/v2-validate-emails
- group: operate
  title: ''
  type: Support
  url: https://www.zerobounce.net/contact-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zerobounce.net/pricing
- group: commercial
  href: https://artifacts.apis.io/zerobounce/plans/zerobounce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zerobounce-plans-pricing.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.zerobounce.net/members/createaccount
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zerobounce.net/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zerobounce.net/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zerobounce
- group: build
  title: ''
  type: GitHub
  url: https://github.com/zerobounce
- group: company
  title: ''
  type: Blog
  url: https://www.zerobounce.net/blog/feed
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zerobounce.net
- group: design
  href: https://artifacts.apis.io/zerobounce/lifecycle/zerobounce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zerobounce-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zerobounce/changelog/zerobounce-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zerobounce-changelog.yml
- group: build
  href: https://artifacts.apis.io/zerobounce/packages/zerobounce-packages.yml
  title: ''
  type: Packages
  url: packages/zerobounce-packages.yml
- group: build
  href: https://artifacts.apis.io/zerobounce/packages/zerobounce-packages.yml
  title: ''
  type: SDKs
  url: packages/zerobounce-packages.yml
- group: agent
  href: https://artifacts.apis.io/zerobounce/mcp/zerobounce-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zerobounce-mcp.yml
- group: build
  href: https://artifacts.apis.io/zerobounce/mcp/zerobounce-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/zerobounce-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/zerobounce/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/zerobounce/llms/zerobounce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zerobounce-llms.txt
- group: auth
  href: https://artifacts.apis.io/zerobounce/authentication/zerobounce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zerobounce-authentication.yml
- group: design
  href: https://artifacts.apis.io/zerobounce/conventions/zerobounce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zerobounce-conventions.yml
- group: design
  href: https://artifacts.apis.io/zerobounce/errors/zerobounce-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zerobounce-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/zerobounce/rate-limits/zerobounce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zerobounce-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/zerobounce/sandbox/zerobounce-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zerobounce-sandbox.yml
- group: design
  href: https://artifacts.apis.io/zerobounce/data-model/zerobounce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zerobounce-data-model.yml
- group: design
  href: https://artifacts.apis.io/zerobounce/asyncapi/zerobounce-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zerobounce-webhooks.yml
- group: other
  href: https://artifacts.apis.io/zerobounce/overlays/zerobounce-validation-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zerobounce-validation-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/zerobounce/collections/zerobounce-api-v2-official.postman_collection.json
  title: ''
  type: Postman
  url: collections/zerobounce-api-v2-official.postman_collection.json
- group: build
  title: ''
  type: Integrations
  url: https://www.zerobounce.net/integrations
- group: commercial
  href: https://artifacts.apis.io/zerobounce/terms/zerobounce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zerobounce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zerobounce/privacy/zerobounce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zerobounce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zerobounce/eligibility/zerobounce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zerobounce-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zerobounce/data-license/zerobounce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zerobounce-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://zerobounce.net/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.zerobounce.net/.well-known/agent-skills/index.json
created: '2026-05-11'
description: ZeroBounce is an email validation and deliverability platform that verifies email addresses, detects spam traps and abuse accounts, scores leads, and helps senders reduce bounce rates and protect sender reputation. The platform provides real-time and batch email validation, credit balance checks, file-based validation jobs, email finder, domain search, activity data, list evaluation and AI scoring through a versioned REST API. The ZeroBounce v2 API uses a per-request api_key parameter with no OAuth or scopes, and is served from region-split hosts for US and EU data residency plus a separate bulk host for asynchronous file jobs, and is described by an official MIT-licensed OpenAPI 3.0 contract at github.com/zerobounce/openapi. ZeroBounce also ships an official MCP server and first-party SDKs across nine languages.
finops:
- has_sources: true
  method: derived
  name: ZeroBounce Finops
  primary_unit: subscription (minimum 10,000 credits)
  service_category: ''
  slug: zerobounce-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zerobounce.png
json_schemas:
- name: EmailFinderSendFileForm
  property_count: 8
  slug: zerobounce-email-finder-send-file-form
- name: IptCreateTest
  property_count: 7
  slug: zerobounce-ipt-create-test
- name: ListEvaluatorResult
  property_count: 11
  slug: zerobounce-list-evaluator-result
- name: ValidateBatchRequest
  property_count: 5
  slug: zerobounce-validate-batch-request
- name: validateBatchResponse
  property_count: 0
  slug: zerobounce-validate-batch-response
- name: validateEmailRequest
  property_count: 2
  slug: zerobounce-validate-email-request
- name: validateEmailResponse
  property_count: 18
  slug: zerobounce-validate-email-response
- name: ValidationSendFileForm
  property_count: 11
  slug: zerobounce-validation-send-file-form
- name: WarmupAddAccount
  property_count: 6
  slug: zerobounce-warmup-add-account
jsonld:
- class_count: 0
  name: Zerobounce Agent Onboarding Faq Context
  property_count: 0
  slug: zerobounce-agent-onboarding-faq
- class_count: 0
  name: Zerobounce Agent Onboarding Howto Context
  property_count: 0
  slug: zerobounce-agent-onboarding-howto
- class_count: 46
  name: Zerobounce Context
  property_count: 169
  slug: zerobounce-context
layout: provider
mcp_servers:
- description: Official ZeroBounce Model Context Protocol server, offered both as a hosted remote server (Streamable HTTP, OAuth 2.1 with dynamic client registration) at https://mcp.zerobounce.net/mcp and as the MIT
  name: ZeroBounce MCP Server
  slug: zerobounce-mcp-server
modified: '2026-12-06'
name: ZeroBounce
nav: Providers
network: true
overview: 'ZeroBounce publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Email Validation API, Validate Email Plugin API (legacy), and 4 more. Tagged areas include Email Verification, Email Deliverability, Marketing, Lead Scoring, and Anti-Spam.


  The ZeroBounce catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 1 Spectral governance ruleset.


  ZeroBounce''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, GitHub presence, and 53 more developer resources.'
plans:
- name: ZeroBounce Plans Pricing
  plan_count: 3
  slug: zerobounce-plans-pricing
- name: ZeroBounce Price Estimates
  plan_count: 0
  slug: zerobounce-price-estimates
random_paper: 4
rate_limits:
- limit_count: 6
  name: ZeroBounce Rate Limits
  slug: zerobounce-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: ZeroBounce API Rules
  rule_count: 58
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 10
  slug: zerobounce-rules
score:
  band: exemplar
  composite: 78.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 73.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.52
  coverage:
    artifact_dirs: 45
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 69.7
    developer_ergonomics: 72.7
    discoverability: 75.0
    operational_transparency: 85.7
  previous_composite: 78.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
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
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/zerobounce/zerobounce-2026-08-17T083321.png
security:
- kind: authentication
  name: ZeroBounce Authentication
  slug: zerobounce-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ZeroBounce Domain Security
  slug: zerobounce-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ZeroBounce Vulnerability Disclosure
  slug: zerobounce-vulnerability-disclosure
  summary_line: Intigriti
- kind: trust-center
  name: ZeroBounce Trust Center
  slug: zerobounce-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 3
skills:
- name: zerobounce-bulk-validate-file
  slug: zerobounce-bulk-validate-file
  url: https://artifacts.apis.io/zerobounce/skills/zerobounce-bulk-validate-file.md
- name: zerobounce-find-and-verify-contact
  slug: zerobounce-find-and-verify-contact
  url: https://artifacts.apis.io/zerobounce/skills/zerobounce-find-and-verify-contact.md
- name: zerobounce-validate-single-email
  slug: zerobounce-validate-single-email
  url: https://artifacts.apis.io/zerobounce/skills/zerobounce-validate-single-email.md
slug: zerobounce
tags:
- Email Verification
- Email Deliverability
- Marketing
- Lead Scoring
- Anti-Spam
- Data Quality
- Email Finder
- Deliverability Monitoring
- DMARC
- Email
website: https://www.zerobounce.net
---
