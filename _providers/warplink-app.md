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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 1
  name: WarpLink Agentic Access
  operation_count: 61
  slug: warplink-app-agentic-access
  summary_line: 61 operations · 33 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.warplink.app/v1
  baseurl_source: declared
  description: The Agent sign-up API from WarpLink, for agent sign-up.
  name: WarpLink Agent sign-up API
  slug: warplink-app-agent-sign-up-api
- baseURL: https://api.warplink.app/v1
  baseurl_source: declared
  description: The Analytics API from WarpLink, for analytics.
  name: WarpLink Analytics API
  slug: warplink-app-analytics-api
- baseURL: https://api.warplink.app/v1
  baseurl_source: declared
  description: The Apps API from WarpLink, for apps.
  name: WarpLink Apps API
  slug: warplink-app-apps-api
- baseURL: https://api.warplink.app/v1
  baseurl_source: declared
  description: The Attribution API from WarpLink, for attribution.
  name: WarpLink Attribution API
  slug: warplink-app-attribution-api
- baseURL: https://api.warplink.app/v1
  baseurl_source: declared
  description: The Domains API from WarpLink, for domains.
  name: WarpLink Domains API
  slug: warplink-app-domains-api
- baseURL: https://api.warplink.app/v1
  baseurl_source: declared
  description: The Exports API from WarpLink, for exports.
  name: WarpLink Exports API
  slug: warplink-app-exports-api
- baseURL: https://api.warplink.app/v1
  baseurl_source: declared
  description: The Installs API from WarpLink, for installs.
  name: WarpLink Installs API
  slug: warplink-app-installs-api
- baseURL: https://api.warplink.app/v1
  baseurl_source: declared
  description: The Invitations API from WarpLink, for invitations.
  name: WarpLink Invitations API
  slug: warplink-app-invitations-api
- baseURL: https://api.warplink.app/v1
  baseurl_source: declared
  description: The Keys API from WarpLink, for keys.
  name: WarpLink Keys API
  slug: warplink-app-keys-api
- baseURL: https://api.warplink.app/v1
  baseurl_source: declared
  description: The Links API from WarpLink, for links.
  name: WarpLink Links API
  slug: warplink-app-links-api
- baseURL: https://api.warplink.app/v1
  baseurl_source: declared
  description: The Organizations API from WarpLink, for organizations.
  name: WarpLink Organizations API
  slug: warplink-app-organizations-api
- baseURL: https://api.warplink.app/v1
  baseurl_source: declared
  description: The Referrals API from WarpLink, for referrals.
  name: WarpLink Referrals API
  slug: warplink-app-referrals-api
- baseURL: https://api.warplink.app/v1
  baseurl_source: declared
  description: The SDK API from WarpLink, for sdk.
  name: WarpLink SDK API
  slug: warplink-app-sdk-api
- baseURL: https://api.warplink.app/v1
  baseurl_source: declared
  description: The Webhooks API from WarpLink, for webhooks.
  name: WarpLink Webhooks API
  slug: warplink-app-webhooks-api
artifact_total: 33
asyncapis:
- description: ''
  name: Warplink App Webhooks
  slug: warplink-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/warplink-app/capabilities/warplink-app-capability-edges.yml
  title: WarpLink Business Capability Map
  type: CapabilityMap
  url: capabilities/warplink-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/warplink-app/agentic-access/warplink-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/warplink-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/warplink-app/rate-limits/warplink-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/warplink-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/warplink-app/plans/warplink-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/warplink-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/warplink-app/rules/warplink-app-rules.yml
  title: ''
  type: Spectral
  url: rules/warplink-app-rules.yml
- group: design
  href: https://artifacts.apis.io/warplink-app/json-ld/warplink-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/warplink-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/warplink-app/vocabulary/warplink-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/warplink-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/warplink-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/warplink-app/asyncapi/warplink-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/warplink-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/warplink-app/data-model/warplink-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/warplink-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/warplink-app/changelog/warplink-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/warplink-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/warplink-app/conventions/warplink-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/warplink-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/warplink-app/conventions/warplink-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/warplink-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/warplink-app/authentication/warplink-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/warplink-app-authentication.yml
- group: operate
  href: https://artifacts.apis.io/warplink-app/lifecycle/warplink-app-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/warplink-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/warplink-app/lifecycle/warplink-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/warplink-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/warplink-app/errors/warplink-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/warplink-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/warplink-app/conformance/warplink-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/warplink-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/warplink-app/llms/warplink-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/warplink-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/warplink-app/well-known/warplink-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/warplink-app-security.txt
- group: agent
  href: https://artifacts.apis.io/warplink-app/well-known/warplink-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/warplink-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/warplink-app/hosts/warplink-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/warplink-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/warplink-app/vendors/warplink-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/warplink-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/warplink-app/packages/warplink-app-packages.yml
  title: ''
  type: Packages
  url: packages/warplink-app-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://dash.warplink.app/auth/signup
- group: auth
  title: ''
  type: Security
  url: https://warplink.app/security
- group: build
  title: ''
  type: SDKs
  url: https://warplink.app/sdks
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WarpLinkApp
- group: operate
  title: ''
  type: ChangeLog
  url: https://warplink.app/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://warplink.app/use-cases/invite-friends-onboarding
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.example.com/hooks/warplink
- group: docs
  title: ''
  type: APIReference
  url: https://warplink.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/warplink-app/security/warplink-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/warplink-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/warplink-app/security/warplink-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warplink-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://warplink.app/
- group: docs
  title: ''
  type: Documentation
  url: https://warplink.app/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://warplink.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://warplink.app/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://warplink.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://warplink.app/terms
- group: operate
  title: ''
  type: Support
  url: https://warplink.app/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.warplink.app
created: '2026-11-28'
description: WarpLink provides link infrastructure for mobile teams, offering deep linking, install attribution, and real‑time analytics via SDKs for iOS, Android, React Native, and Flutter. The service includes a free MCP server, open‑source SDKs, a REST API, and a dashboard for monitoring link performance. It targets developers building mobile experiences and supports AI‑coding agents with extensive documentation and tooling.
image: https://warplink.app/og-image.png?v=teal-tile
json_schemas:
- name: App
  property_count: 34
  slug: warplink-app-app
- name: AttributionAttempt
  property_count: 18
  slug: warplink-app-attribution-attempt
- name: ExportJob
  property_count: 37
  slug: warplink-app-export-job
- name: Install
  property_count: 18
  slug: warplink-app-install
- name: Link
  property_count: 29
  slug: warplink-app-link
- name: SdkSetup
  property_count: 16
  slug: warplink-app-sdk-setup
jsonld:
- class_count: 35
  name: Warplink App Context
  property_count: 241
  slug: warplink-app-context
layout: provider
modified: '2026-11-28'
name: WarpLink
nav: Providers
network: true
overview: 'WarpLink publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Agent sign-up API, Analytics API, Apps API, and 11 more. Tagged areas include Mobile, Deep Linking, Attribution, Analytics, and SDK.


  The WarpLink catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  WarpLink''s developer surface includes changelog, authentication, signup flow, getting-started guide, API reference, documentation, pricing, and 35 more developer resources.'
plans:
- name: WarpLink Plans Pricing
  plan_count: 5
  slug: warplink-app-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: WarpLink Rate Limits
  slug: warplink-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: WarpLink API Rules
  rule_count: 53
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 10
  slug: warplink-app-rules
score:
  band: strong
  composite: 64.1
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
    base: 62.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.14
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 59.9
    discoverability: 83.9
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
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
security:
- kind: authentication
  name: WarpLink Authentication
  slug: warplink-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: WarpLink Domain Security
  slug: warplink-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WarpLink Vulnerability Disclosure
  slug: warplink-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: warplink-app-create-and-retrieve-app
  slug: warplink-app-create-and-retrieve-app
  url: https://artifacts.apis.io/warplink-app/skills/warplink-app-create-and-retrieve-app.md
- name: warplink-app-create-link
  slug: warplink-app-create-link
  url: https://artifacts.apis.io/warplink-app/skills/warplink-app-create-link.md
- name: warplink-app-invitation-workflow
  slug: warplink-app-invitation-workflow
  url: https://artifacts.apis.io/warplink-app/skills/warplink-app-invitation-workflow.md
- name: warplink-app-webhook-endpoint-setup
  slug: warplink-app-webhook-endpoint-setup
  url: https://artifacts.apis.io/warplink-app/skills/warplink-app-webhook-endpoint-setup.md
slug: warplink-app
tags:
- Mobile
- Deep Linking
- Attribution
- Analytics
- SDK
website: https://warplink.app/
---
