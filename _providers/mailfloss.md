---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: mailfloss Agentic Access
  operation_count: 33
  slug: mailfloss-agentic-access
  summary_line: 33 operations · 14 acting
api_count: 2
apis:
- baseURL: https://api.mailfloss.com
  baseurl_source: declared
  description: Account info, credits, API key management
  name: mailfloss Account API
  slug: mailfloss-account-api
- baseURL: https://api.mailfloss.com
  baseurl_source: declared
  description: Asynchronous batch verification jobs
  name: mailfloss Batch API
  slug: mailfloss-batch-api
- baseURL: https://api.mailfloss.com
  baseurl_source: declared
  description: ESP connections — connect, list, manage, and configure email-platform integrations (incl. per-connection keyword rules)
  name: mailfloss Integrations API
  slug: mailfloss-integrations-api
- baseURL: https://api.mailfloss.com
  baseurl_source: declared
  description: Data privacy / erasure API
  name: mailfloss Privacy API
  slug: mailfloss-privacy-api
- baseURL: https://api.mailfloss.com
  baseurl_source: declared
  description: Verification usage analytics
  name: mailfloss Reports API
  slug: mailfloss-reports-api
- baseURL: https://api.mailfloss.com
  baseurl_source: declared
  description: Organization members / seats
  name: mailfloss Team API
  slug: mailfloss-team-api
- baseURL: https://api.mailfloss.com
  baseurl_source: spec
  description: ''
  name: mailfloss Verification API
  slug: mailfloss-verification-api
- baseURL: https://api.mailfloss.com
  baseurl_source: declared
  description: Single-email verification endpoints
  name: mailfloss API
  slug: mailfloss-api
- baseURL: https://api.mailfloss.com
  baseurl_source: declared
  description: Webhook subscriptions — event notifications POSTed to your endpoints
  name: mailfloss Webhooks API
  slug: mailfloss-webhooks-api
- baseURL: https://api.mailfloss.com/
  baseurl_source: declared
  description: mailfloss email batch verification API
  name: Mailfloss batch verify API
  slug: mailfloss-batch-verify-api
- baseURL: https://api.mailfloss.com/
  baseurl_source: declared
  description: mailfloss email verification API
  name: Mailfloss Verify API
  slug: mailfloss-verify-api
artifact_total: 30
asyncapis:
- description: ''
  name: Mailfloss Webhooks
  slug: mailfloss-webhooks
common:
- group: design
  href: https://artifacts.apis.io/mailfloss/asyncapi/mailfloss-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mailfloss-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/mailfloss/finops/mailfloss-finops.yml
  title: ''
  type: FinOps
  url: finops/mailfloss-finops.yml
- group: build
  href: https://artifacts.apis.io/mailfloss/integrations/mailfloss-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mailfloss-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mailfloss/capabilities/mailfloss-capability-edges.yml
  title: Mailfloss Business Capability Map
  type: CapabilityMap
  url: capabilities/mailfloss-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mailfloss/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mailfloss/agentic-access/mailfloss-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailfloss-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mailfloss/rate-limits/mailfloss-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mailfloss-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mailfloss/plans/mailfloss-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailfloss-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailfloss/rules/mailfloss-rules.yml
  title: ''
  type: Spectral
  url: rules/mailfloss-rules.yml
- group: design
  href: https://artifacts.apis.io/mailfloss/json-ld/mailfloss-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailfloss-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailfloss/vocabulary/mailfloss-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailfloss-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mailfloss/data-model/mailfloss-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailfloss-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailfloss/conventions/mailfloss-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mailfloss-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailfloss/conventions/mailfloss-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailfloss-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mailfloss/security/mailfloss-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mailfloss-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mailfloss/authentication/mailfloss-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailfloss-authentication.yml
- group: operate
  href: https://artifacts.apis.io/mailfloss/lifecycle/mailfloss-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mailfloss-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mailfloss/lifecycle/mailfloss-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mailfloss-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mailfloss/errors/mailfloss-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailfloss-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailfloss/conformance/mailfloss-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailfloss-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailfloss/llms/mailfloss-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailfloss-llms.txt
- group: auth
  href: https://artifacts.apis.io/mailfloss/well-known/mailfloss-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailfloss-security.txt
- group: agent
  href: https://artifacts.apis.io/mailfloss/well-known/mailfloss-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailfloss-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailfloss/hosts/mailfloss-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailfloss-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailfloss/vendors/mailfloss-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailfloss-vendors.yml
- group: build
  href: https://artifacts.apis.io/mailfloss/packages/mailfloss-packages.yml
  title: ''
  type: Packages
  url: packages/mailfloss-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@mailfloss/sdk
- group: start
  title: ''
  type: Login
  url: https://app.mailfloss.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.mailfloss.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mailfloss
- group: auth
  href: https://artifacts.apis.io/mailfloss/security/mailfloss-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mailfloss-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mailfloss/security/mailfloss-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailfloss-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailfloss.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.mailfloss.com
- group: docs
  title: ''
  type: APIReference
  url: https://developers.mailfloss.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.mailfloss.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.mailfloss.com
- group: company
  title: ''
  type: Blog
  url: https://mailfloss.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mailfloss.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailfloss.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailfloss.com/privacy
- group: commercial
  href: https://artifacts.apis.io/mailfloss/terms/mailfloss-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mailfloss-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mailfloss/privacy/mailfloss-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mailfloss-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mailfloss/eligibility/mailfloss-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mailfloss-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mailfloss/ai-preferences/mailfloss-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mailfloss-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mailfloss/data-license/mailfloss-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mailfloss-data-license.yml
- group: operate
  title: ''
  type: Status
  url: https://status.mailfloss.com
- group: agent
  title: ''
  type: MCPServer
  url: https://api.mailfloss.com/mcp
- group: auth
  title: ''
  type: X-OAuthProtectedResource
  url: https://api.mailfloss.com/.well-known/oauth-protected-resource
- group: docs
  title: ''
  type: X-OpenAPICanonical
  url: https://api.mailfloss.com/v1/openapi.json
- group: other
  title: ''
  type: APIsJSON
  url: https://mailfloss.com/apis.json
- group: agent
  href: https://artifacts.apis.io/mailfloss/mcp/mailfloss-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/mailfloss-mcp.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mailfloss/mailfloss-mcp
created: '2026-11-03'
description: mailfloss provides an automated email verification service that cleans email lists on autopilot, preventing bot sign‑ups, typos, and bounces. Founded to solve deliverability problems, it integrates with major ESPs, offers real‑time typo fixing, and supports teams of any size. The platform runs continuously, protecting sender reputation and reducing ad spend by ensuring only valid addresses remain in marketing lists.
finops:
- has_sources: true
  method: derived
  name: mailfloss Finops
  primary_unit: subscription
  service_category: ''
  slug: mailfloss-finops
  template: false
image: https://mailfloss.com/og-default.png
json_schemas:
- name: BatchVerify
  property_count: 1
  slug: mailfloss-batch-verify
- name: JobCancel
  property_count: 1
  slug: mailfloss-job-cancel
- name: Job
  property_count: 10
  slug: mailfloss-job
- name: ResultsArray
  property_count: 0
  slug: mailfloss-results-array
- name: Verify
  property_count: 10
  slug: mailfloss-verify
jsonld:
- class_count: 1
  name: Mailfloss Context
  property_count: 1
  slug: mailfloss-context
layout: provider
mcp_servers:
- description: ''
  name: mailfloss MCP Server
  slug: mcp
modified: '2026-11-11'
name: mailfloss
nav: Providers
network: true
overview: 'mailfloss publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Batch API, Integrations API, and 8 more. Tagged areas include Email Verification, Marketing, Software-as-a-Service, Automation, and Deliverability.


  The mailfloss catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  mailfloss'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 46 more developer resources.'
plans:
- name: mailfloss Plans Pricing
  plan_count: 4
  slug: mailfloss-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: mailfloss Rate Limits
  slug: mailfloss-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: mailfloss API Rules
  rule_count: 70
  severity_counts:
    error: 56
    hint: 0
    info: 8
    warn: 6
  slug: mailfloss-rules
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.64
  coverage:
    artifact_dirs: 41
    catalog_earned: 69.8
    catalog_earned_first_party: 20.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 76.1
    developer_ergonomics: 64.5
    discoverability: 68.3
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailfloss/mailfloss-2026-12-08T225801.png
security:
- kind: authentication
  name: mailfloss Authentication
  slug: mailfloss-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: mailfloss Domain Security
  slug: mailfloss-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: mailfloss Vulnerability Disclosure
  slug: mailfloss-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: mailfloss-batch-verify
  slug: mailfloss-batch-verify
  url: https://artifacts.apis.io/mailfloss/skills/mailfloss-batch-verify.md
- name: mailfloss-connect-and-test-integration
  slug: mailfloss-connect-and-test-integration
  url: https://artifacts.apis.io/mailfloss/skills/mailfloss-connect-and-test-integration.md
- name: mailfloss-manage-webhooks
  slug: mailfloss-manage-webhooks
  url: https://artifacts.apis.io/mailfloss/skills/mailfloss-manage-webhooks.md
slug: mailfloss
tags:
- Email Verification
- Marketing
- Software-as-a-Service
- Automation
- Deliverability
website: https://mailfloss.com/
---
