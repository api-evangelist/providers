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
  - sandbox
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: 1Lookup Agentic Access
  operation_count: 92
  slug: 1lookup-io-agentic-access
  summary_line: 92 operations · 36 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.1lookup.io/api/v1
  baseurl_source: declared
  description: Plan, credit balance and usage.
  name: 1Lookup Account API
  slug: 1lookup-io-account-api
- baseURL: https://app.1lookup.io/api/v1
  baseurl_source: declared
  description: Run one product over a list of inputs in the background.
  name: 1Lookup Bulk API
  slug: 1lookup-io-bulk-api
- baseURL: https://app.1lookup.io/api/v1
  baseurl_source: declared
  description: Verify and enrich business and property records.
  name: 1Lookup Business API
  slug: 1lookup-io-business-api
- baseURL: https://app.1lookup.io/api/v1
  baseurl_source: declared
  description: Transcribe audio and video.
  name: 1Lookup Content API
  slug: 1lookup-io-content-api
- baseURL: https://app.1lookup.io/api/v1
  baseurl_source: declared
  description: Verify deliverability of email addresses.
  name: 1Lookup Email API
  slug: 1lookup-io-email-api
- baseURL: https://app.1lookup.io/api/v1
  baseurl_source: declared
  description: Turn one identifier into a fuller contact or company record.
  name: 1Lookup Enrichment API
  slug: 1lookup-io-enrichment-api
- baseURL: https://app.1lookup.io/api/v1
  baseurl_source: declared
  description: Geolocate IP addresses and flag proxies and VPNs.
  name: 1Lookup IP API
  slug: 1lookup-io-ip-api
- baseURL: https://app.1lookup.io/api/v1
  baseurl_source: declared
  description: Recheck phone numbers or contacts on a schedule and record what changes.
  name: 1Lookup Monitoring API
  slug: 1lookup-io-monitoring-api
- baseURL: https://app.1lookup.io/api/v1
  baseurl_source: declared
  description: Validate, classify and scrub phone numbers.
  name: 1Lookup Phone API
  slug: 1lookup-io-phone-api
- baseURL: https://app.1lookup.io/api/v1
  baseurl_source: declared
  description: Search, keyword and backlink intelligence.
  name: 1Lookup SEO API
  slug: 1lookup-io-seo-api
- baseURL: https://app.1lookup.io/api/v1
  baseurl_source: declared
  description: Live public social-media data.
  name: 1Lookup Social API
  slug: 1lookup-io-social-api
- baseURL: https://app.1lookup.io/api/v1
  baseurl_source: declared
  description: Read and extract data from web pages.
  name: 1Lookup Web API
  slug: 1lookup-io-web-api
artifact_total: 42
common:
- group: agent
  href: https://artifacts.apis.io/1lookup-io/agentic-access/1lookup-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/1lookup-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/1lookup-io/rate-limits/1lookup-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1lookup-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/1lookup-io/plans/1lookup-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1lookup-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/1lookup-io/rules/1lookup-io-rules.yml
  title: ''
  type: Spectral
  url: rules/1lookup-io-rules.yml
- group: design
  href: https://artifacts.apis.io/1lookup-io/json-ld/1lookup-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/1lookup-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/1lookup-io/vocabulary/1lookup-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/1lookup-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/1lookup-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/1lookup-io/data-model/1lookup-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/1lookup-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/1lookup-io/components/1lookup-io-components.yml
  title: ''
  type: Components
  url: components/1lookup-io-components.yml
- group: design
  href: https://artifacts.apis.io/1lookup-io/conventions/1lookup-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/1lookup-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/1lookup-io/conventions/1lookup-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/1lookup-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/1lookup-io/sandbox/1lookup-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/1lookup-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/1lookup-io/scopes/1lookup-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/1lookup-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/1lookup-io/lifecycle/1lookup-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/1lookup-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/1lookup-io/lifecycle/1lookup-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/1lookup-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/1lookup-io/errors/1lookup-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/1lookup-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/1lookup-io/errors/1lookup-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/1lookup-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/1lookup-io/conformance/1lookup-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1lookup-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/1lookup-io/overlays/1lookup-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/1lookup-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/1lookup-io/llms/1lookup-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1lookup-io-llms.txt
- group: build
  href: https://artifacts.apis.io/1lookup-io/mcp/1lookup-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/1lookup-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/1lookup-io/mcp/1lookup-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/1lookup-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/1lookup-io/well-known/1lookup-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/1lookup-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/1lookup-io/hosts/1lookup-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/1lookup-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/1lookup-io/integrations/1lookup-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/1lookup-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/1lookup-io/vendors/1lookup-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/1lookup-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/1lookup-io/packages/1lookup-io-packages.yml
  title: ''
  type: SDKs
  url: packages/1lookup-io-packages.yml
- group: build
  href: https://artifacts.apis.io/1lookup-io/packages/1lookup-io-packages.yml
  title: ''
  type: Packages
  url: packages/1lookup-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/1lookup-io/authentication/1lookup-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/1lookup-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/1lookup-io/security/1lookup-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1lookup-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.1lookup.io
- group: docs
  title: ''
  type: Documentation
  url: https://app.1lookup.io/api
- group: docs
  title: ''
  type: APIReference
  url: https://app.1lookup.io/api
- group: docs
  title: ''
  type: OpenAPI
  url: https://www.1lookup.io/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.1lookup.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.1lookup.io/blog
- group: operate
  title: ''
  type: Support
  url: https://help.1lookup.io/en/
- group: start
  title: ''
  type: SignUp
  url: https://app.1lookup.io/signup
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/onelookup-api/1lookup-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.1lookup.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.1lookup.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/1lookup
- group: other
  title: ''
  type: X
  url: https://x.com/1LookupApp
created: '2026-12-24'
description: 1Lookup (1Lookup Inc.) is a data verification and enrichment platform at 1lookup.io, offered as a REST API and a hosted MCP server. It validates phone numbers, email addresses, IP addresses and domains, returning signals such as line type, carrier, HLR reachability, portability, spam and robocall status, Do Not Call and litigator flags, email deliverability, IP location and proxy detection, and it enriches companies, contacts and keywords. The same credit-based engine backs a dashboard with batch CSV validation. Not to be confused with the separate 1lookup.dev provider (slug 1lookup).
image: https://www.1lookup.io/images/featured/pages/homepage-v2.png
json_schemas:
- name: Account
  property_count: 6
  slug: 1lookup-io-account
- name: AddressVerificationResult
  property_count: 6
  slug: 1lookup-io-address-verification-result
- name: BulkJobCreated
  property_count: 5
  slug: 1lookup-io-bulk-job-created
- name: BulkJobResults
  property_count: 7
  slug: 1lookup-io-bulk-job-results
- name: BulkJobStatus
  property_count: 10
  slug: 1lookup-io-bulk-job-status
- name: EmailResult
  property_count: 7
  slug: 1lookup-io-email-result
- name: HlrResult
  property_count: 6
  slug: 1lookup-io-hlr-result
- name: IpResult
  property_count: 6
  slug: 1lookup-io-ip-result
- name: JobChangeEvent
  property_count: 7
  slug: 1lookup-io-job-change-event
- name: JobChangeMonitor
  property_count: 9
  slug: 1lookup-io-job-change-monitor
- name: LinkedinEmailFinderResult
  property_count: 6
  slug: 1lookup-io-linkedin-email-finder-result
- name: LookupResult
  property_count: 6
  slug: 1lookup-io-lookup-result
- name: NumberMonitorEvent
  property_count: 7
  slug: 1lookup-io-number-monitor-event
- name: NumberMonitor
  property_count: 10
  slug: 1lookup-io-number-monitor
- name: PhoneResult
  property_count: 6
  slug: 1lookup-io-phone-result
- name: PhoneSpamResult
  property_count: 7
  slug: 1lookup-io-phone-spam-result
- name: ReverseEmailResult
  property_count: 6
  slug: 1lookup-io-reverse-email-result
- name: ReversePhoneResult
  property_count: 6
  slug: 1lookup-io-reverse-phone-result
jsonld:
- class_count: 32
  name: 1Lookup Io Context
  property_count: 82
  slug: 1lookup-io-context
layout: provider
mcp_servers:
- description: Hosted remote MCP server run by 1Lookup. It exposes phone validation, email verification, IP lookup, bulk verification and account balance as five tools. Billing uses the same credits as the REST API.
  name: 1Lookup MCP Server
  slug: 1lookup-mcp-server
modified: '2026-12-24'
name: 1Lookup
nav: Providers
network: true
overview: '1Lookup publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Bulk API, Business API, and 9 more. Tagged areas include Company, Phone Validation, Email Verification, IP Geolocation, and Data Enrichment.


  The 1Lookup catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  1Lookup''s developer surface includes sandbox, authentication, documentation, API reference, pricing, engineering blog, support, and 36 more developer resources.'
plans:
- name: 1Lookup Plans Pricing
  plan_count: 5
  slug: 1lookup-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: 1Lookup Rate Limits
  slug: 1lookup-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: 1Lookup API Rules
  rule_count: 74
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 6
  slug: 1lookup-io-rules
scopes:
- name: 1Lookup Scopes
  scope_count: 1
  slug: 1lookup-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.28
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 83.7
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: 1Lookup Authentication
  slug: 1lookup-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: 1Lookup Domain Security
  slug: 1lookup-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: bulk-verification
  slug: 1lookup-io-bulk-verification
  url: https://artifacts.apis.io/1lookup-io/skills/1lookup-io-bulk-verification.md
- name: number-monitoring
  slug: 1lookup-io-number-monitoring
  url: https://artifacts.apis.io/1lookup-io/skills/1lookup-io-number-monitoring.md
- name: verify-contact
  slug: 1lookup-io-verify-contact
  url: https://artifacts.apis.io/1lookup-io/skills/1lookup-io-verify-contact.md
slug: 1lookup-io
tags:
- Company
- Phone Validation
- Email Verification
- IP Geolocation
- Data Enrichment
- HLR Lookup
- Fraud Prevention
- MCP
website: https://www.1lookup.io
---
