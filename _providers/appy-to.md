---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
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
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: Appy Agentic Access
  operation_count: 44
  slug: appy-to-agentic-access
  summary_line: 44 operations · 24 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.appy.to
  baseurl_source: declared
  description: Check which account and plan a credential belongs to.
  name: Appy Account API
  slug: appy-to-account-api
- baseURL: https://api.appy.to
  baseurl_source: declared
  description: Create, list and revoke secret keys. Only a signed-in dashboard session can manage keys.
  name: Appy API keys API
  slug: appy-to-api-keys-api
- baseURL: https://api.appy.to
  baseurl_source: declared
  description: Register the iOS and Android apps that use the Appy SDK. Each app gets a subdomain of `appy.to` that serves the Universal Link and App Link verification files, and a publishable key for the SDK. Avail
  name: Appy Apps API
  slug: appy-to-apps-api
- baseURL: https://api.appy.to
  baseurl_source: declared
  description: Server-side access to installs and events. Send events your backend knows about (renewals, refunds, orders confirmed after payment), look up which link brought a given install or user, and delete an i
  name: Appy Attribution API
  slug: appy-to-attribution-api
- baseURL: https://api.appy.to
  baseurl_source: declared
  description: 'The two endpoints an app calls with its publishable key. The Appy iOS and Android SDKs use them, and any other runtime can call them directly: React Native, Flutter, Unity, a web view or your own code'
  name: Appy Client API
  slug: appy-to-client-api-api
- baseURL: https://api.appy.to
  baseurl_source: declared
  description: Serve your links on your own domain, such as `https://go.acme.com/spring`. Add a hostname, create the one CNAME record shown in `dns`, and Appy checks DNS, issues the certificate and switches the doma
  name: Appy Domains API
  slug: appy-to-domains-api
- baseURL: https://api.appy.to
  baseurl_source: declared
  description: 'Smart links route each visitor to the right destination: the App Store for iPhones and iPads, Google Play for Android, AppGallery, Galaxy Store or GetApps for Huawei, Samsung and Xiaomi phones, RuStor'
  name: Appy Links API
  slug: appy-to-links-api
- baseURL: https://api.appy.to
  baseurl_source: declared
  description: 'Send each install and event to an ad network or to your own server. A postback is an HTTPS URL Appy calls when its trigger happens: `install` fires once per new install, after Appy has the final attri'
  name: Appy Postbacks API
  slug: appy-to-postbacks-api
- baseURL: https://api.appy.to
  baseurl_source: declared
  description: Click statistics per link and for the whole account, links ranked by clicks, and install and event conversions per app.
  name: Appy Statistics API
  slug: appy-to-statistics-api
artifact_total: 39
common:
- group: other
  href: https://artifacts.apis.io/appy-to/capabilities/appy-to-capability-edges.yml
  title: Appy Business Capability Map
  type: CapabilityMap
  url: capabilities/appy-to-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/appy-to/agentic-access/appy-to-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appy-to-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/appy-to/rate-limits/appy-to-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appy-to-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/appy-to/plans/appy-to-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appy-to-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/appy-to/rules/appy-to-rules.yml
  title: ''
  type: Spectral
  url: rules/appy-to-rules.yml
- group: design
  href: https://artifacts.apis.io/appy-to/json-ld/appy-to-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/appy-to-context.jsonld
- group: design
  href: https://artifacts.apis.io/appy-to/vocabulary/appy-to-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/appy-to-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/appy-to/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/appy-to/data-model/appy-to-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appy-to-data-model.yml
- group: auth
  href: https://artifacts.apis.io/appy-to/authentication/appy-to-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appy-to-authentication.yml
- group: design
  href: https://artifacts.apis.io/appy-to/errors/appy-to-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appy-to-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appy-to/conformance/appy-to-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appy-to-conformance.yml
- group: agent
  href: https://artifacts.apis.io/appy-to/llms/appy-to-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appy-to-llms.txt
- group: agent
  href: https://artifacts.apis.io/appy-to/mcp/appy-to-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/appy-to-mcp.yml
- group: auth
  href: https://artifacts.apis.io/appy-to/well-known/appy-to-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/appy-to-security.txt
- group: agent
  href: https://artifacts.apis.io/appy-to/well-known/appy-to-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appy-to-well-known.yml
- group: other
  href: https://artifacts.apis.io/appy-to/hosts/appy-to-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appy-to-hosts.yml
- group: other
  href: https://artifacts.apis.io/appy-to/vendors/appy-to-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appy-to-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://appy.to/security
- group: build
  title: ''
  type: SDKs
  url: https://appy.to/features/sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://appy.to/pricing
- group: start
  title: ''
  type: Login
  url: https://appy.to/account/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appy-to
- group: operate
  title: ''
  type: ChangeLog
  url: https://appy.to/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://api.appy.to/docs
- group: auth
  href: https://artifacts.apis.io/appy-to/security/appy-to-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/appy-to-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/appy-to/security/appy-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appy-to-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appy.to/
- group: docs
  title: ''
  type: Documentation
  url: https://appy.to/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://appy.to/docs/api
- group: operate
  title: ''
  type: Support
  url: https://appy.to/support
- group: company
  title: ''
  type: Blog
  url: https://appy.to/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appy.to/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appy.to/legal/privacy
created: '2026-11-29'
description: Appy provides a smart link platform that routes mobile users to the appropriate destination—App Store, Google Play, Huawei AppGallery, in‑app content, or a website—using deep links, universal links, and dynamic QR codes. It offers analytics on clicks, devices, countries, and campaign performance, along with SDKs for iOS, Android, Flutter, and React Native, and a REST API and MCP server for custom integrations.
image: https://appy.to/og/en/home.png
json_schemas:
- name: Account
  property_count: 6
  slug: appy-to-account
- name: ApiKeyCreated
  property_count: 7
  slug: appy-to-api-key-created
- name: ApiKey
  property_count: 6
  slug: appy-to-api-key
- name: AppCreate
  property_count: 7
  slug: appy-to-app-create
- name: App
  property_count: 12
  slug: appy-to-app
- name: AppStats
  property_count: 9
  slug: appy-to-app-stats
- name: AppUpdate
  property_count: 6
  slug: appy-to-app-update
- name: Domain
  property_count: 13
  slug: appy-to-domain
- name: InstallRecord
  property_count: 14
  slug: appy-to-install-record
- name: LinkImportReport
  property_count: 11
  slug: appy-to-link-import-report
- name: LinkImport
  property_count: 4
  slug: appy-to-link-import
- name: PostbackCreate
  property_count: 8
  slug: appy-to-postback-create
- name: PostbackDelivery
  property_count: 11
  slug: appy-to-postback-delivery
- name: Postback
  property_count: 12
  slug: appy-to-postback
- name: PostbackTestResult
  property_count: 4
  slug: appy-to-postback-test-result
- name: PostbackUpdate
  property_count: 7
  slug: appy-to-postback-update
- name: SdkOpenRequest
  property_count: 12
  slug: appy-to-sdk-open-request
jsonld:
- class_count: 65
  name: Appy To Context
  property_count: 208
  slug: appy-to-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.appy.to requiring an API key.
  name: Appy MCP Server
  slug: appy-to-mcp-yml
modified: '2026-11-29'
name: Appy
nav: Providers
network: true
overview: 'Appy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, API keys API, Apps API, and 6 more. Tagged areas include Company, Deep Links, Smart Links, QR Codes, and Marketing.


  The Appy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Appy''s developer surface includes authentication, pricing, changelog, API reference, documentation, getting-started guide, support, and 27 more developer resources.'
plans:
- name: Appy Plans Pricing
  plan_count: 4
  slug: appy-to-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: Appy Rate Limits
  slug: appy-to-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Appy API Rules
  rule_count: 70
  severity_counts:
    error: 60
    hint: 0
    info: 5
    warn: 5
  slug: appy-to-rules
score:
  band: exemplar
  composite: 66.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.62
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 86.2
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 57.1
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
      marker_coverage: 100.0
      total: 9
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/appy-to/appy-to-2026-12-08T192639.png
security:
- kind: authentication
  name: Appy Authentication
  slug: appy-to-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Appy Domain Security
  slug: appy-to-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Appy Vulnerability Disclosure
  slug: appy-to-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: appy-to-create-and-retrieve-app
  slug: appy-to-create-and-retrieve-app
  url: https://artifacts.apis.io/appy-to/skills/appy-to-create-and-retrieve-app.md
- name: appy-to-create-and-test-postback
  slug: appy-to-create-and-test-postback
  url: https://artifacts.apis.io/appy-to/skills/appy-to-create-and-test-postback.md
- name: appy-to-link-statistics
  slug: appy-to-link-statistics
  url: https://artifacts.apis.io/appy-to/skills/appy-to-link-statistics.md
- name: appy-to-report-app-open
  slug: appy-to-report-app-open
  url: https://artifacts.apis.io/appy-to/skills/appy-to-report-app-open.md
slug: appy-to
tags:
- Company
- Deep Links
- Smart Links
- QR Codes
- Marketing
- Analytics
website: https://appy.to/
---
