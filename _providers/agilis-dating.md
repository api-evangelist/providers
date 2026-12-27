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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 78.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Agilis Agentic Access
  operation_count: 21
  slug: agilis-dating-agentic-access
  summary_line: 21 operations · 9 acting
api_count: 5
apis:
- baseURL: https://ads.agilis.dating
  baseurl_source: declared
  description: Create, price-estimate, list, pause, resume and delete Offers shown to nearby Agilis members, read Offer analytics, and add free test funds in Test mode.
  name: 'Agilis Advertising API: Offers'
  slug: agilis-dating-offers-api
- baseURL: https://ads.agilis.dating
  baseurl_source: declared
  description: Preview, publish, edit, reschedule, cancel and delete Events listed in the members Events tab, and read Event configuration, categories, currencies and analytics.
  name: 'Agilis Advertising API: Events'
  slug: agilis-dating-events-api
- baseURL: https://ads.agilis.dating
  baseurl_source: declared
  description: Register and manage signed webhook endpoints, roll secrets, send test deliveries, and list, inspect and resend webhook events for Offer, Event, balance, invoice and terms changes.
  name: 'Agilis Advertising API: Webhooks'
  slug: agilis-dating-webhooks-api
- baseURL: https://ads.agilis.dating
  baseurl_source: declared
  description: 'Reference data for building Offers: Offer categories and member interests used for targeting.'
  name: 'Agilis Advertising API: Reference'
  slug: agilis-dating-reference-api
- description: Remote streamable-HTTP MCP server exposing the Advertising API as tools for AI assistants, with Ad Portal OAuth sign-in or an API key, in Test or Live mode.
  name: Agilis Advertising MCP Server
  slug: agilis-dating-mcp
artifact_total: 26
common:
- group: commercial
  href: https://artifacts.apis.io/agilis-dating/finops/agilis-dating-finops.yml
  title: ''
  type: FinOps
  url: finops/agilis-dating-finops.yml
- group: other
  href: https://artifacts.apis.io/agilis-dating/overlays/agilis-dating-presentation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agilis-dating-presentation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/agilis-dating/capabilities/agilis-dating-capability-edges.yml
  title: Agilis Business Capability Map
  type: CapabilityMap
  url: capabilities/agilis-dating-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/agilis-dating/rate-limits/agilis-dating-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agilis-dating-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/agilis-dating/cli/agilis-dating-cli.yml
  title: ''
  type: CLI
  url: cli/agilis-dating-cli.yml
- group: operate
  href: https://artifacts.apis.io/agilis-dating/changelog/agilis-dating-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agilis-dating-changelog.yml
- group: start
  href: https://artifacts.apis.io/agilis-dating/sandbox/agilis-dating-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agilis-dating-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.agilis.dating/trust
- group: auth
  href: https://artifacts.apis.io/agilis-dating/security/agilis-dating-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/agilis-dating-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.agilis.dating/deprecation.yml
- group: design
  href: https://artifacts.apis.io/agilis-dating/lifecycle/agilis-dating-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agilis-dating-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/agilis-dating/a2a/agilis-dating-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agilis-dating-a2a.yml
- group: build
  href: https://artifacts.apis.io/agilis-dating/mcp/agilis-dating-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agilis-dating-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agilis-dating/mcp/agilis-dating-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agilis-dating-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agilis-dating/well-known/agilis-dating-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agilis-dating-status-security.txt
- group: auth
  href: https://artifacts.apis.io/agilis-dating/well-known/agilis-dating-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agilis-dating-security.txt
- group: auth
  href: https://artifacts.apis.io/agilis-dating/well-known/agilis-dating-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agilis-dating-app-security.txt
- group: auth
  href: https://artifacts.apis.io/agilis-dating/well-known/agilis-dating-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agilis-dating-api-security.txt
- group: auth
  href: https://artifacts.apis.io/agilis-dating/well-known/agilis-dating-ads-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agilis-dating-ads-security.txt
- group: auth
  href: https://artifacts.apis.io/agilis-dating/well-known/agilis-dating-adportal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agilis-dating-adportal-security.txt
- group: build
  href: https://artifacts.apis.io/agilis-dating/packages/agilis-dating-packages.yml
  title: ''
  type: SDKs
  url: packages/agilis-dating-packages.yml
- group: build
  href: https://artifacts.apis.io/agilis-dating/packages/agilis-dating-packages.yml
  title: ''
  type: Packages
  url: packages/agilis-dating-packages.yml
- group: auth
  href: https://artifacts.apis.io/agilis-dating/security/agilis-dating-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agilis-dating-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/agilis-dating/security/agilis-dating-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agilis-dating-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/agilis-dating/agentic-access/agilis-dating-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agilis-dating-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/agilis-dating/plans/agilis-dating-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agilis-dating-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agilis-dating/rules/agilis-dating-rules.yml
  title: ''
  type: Spectral
  url: rules/agilis-dating-rules.yml
- group: design
  href: https://artifacts.apis.io/agilis-dating/json-ld/agilis-dating-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agilis-dating-context.jsonld
- group: design
  href: https://artifacts.apis.io/agilis-dating/vocabulary/agilis-dating-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agilis-dating-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agilis-dating/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agilis-dating/data-model/agilis-dating-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agilis-dating-data-model.yml
- group: design
  href: https://artifacts.apis.io/agilis-dating/conventions/agilis-dating-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agilis-dating-conventions.yml
- group: design
  href: https://artifacts.apis.io/agilis-dating/conventions/agilis-dating-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agilis-dating-conventions.yml
- group: design
  href: https://artifacts.apis.io/agilis-dating/errors/agilis-dating-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agilis-dating-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agilis-dating/conformance/agilis-dating-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agilis-dating-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agilis-dating/llms/agilis-dating-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agilis-dating-llms.txt
- group: agent
  href: https://artifacts.apis.io/agilis-dating/well-known/agilis-dating-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agilis-dating-well-known.yml
- group: other
  href: https://artifacts.apis.io/agilis-dating/hosts/agilis-dating-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agilis-dating-hosts.yml
- group: other
  href: https://artifacts.apis.io/agilis-dating/vendors/agilis-dating-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agilis-dating-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agilis-dating/authentication/agilis-dating-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agilis-dating-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agilis-dating/security/agilis-dating-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agilis-dating-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/agilis-dating/terms/agilis-dating-usage-terms.yml
  title: provider-authored, verbatim from https://www.agilis.dating/usage-terms.yml
  type: UsageTerms
  url: terms/agilis-dating-usage-terms.yml
- group: other
  href: https://artifacts.apis.io/agilis-dating/terms/agilis-dating-data-processing.yml
  title: provider-authored, verbatim from https://www.agilis.dating/data-processing.yml
  type: DataProcessing
  url: terms/agilis-dating-data-processing.yml
- group: other
  href: https://artifacts.apis.io/agilis-dating/terms/agilis-dating-eligibility.yml
  title: provider-authored, verbatim from https://www.agilis.dating/eligibility.yml
  type: Eligibility
  url: terms/agilis-dating-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agilis-dating/terms/agilis-dating-ai-preferences.yml
  title: provider-authored, verbatim from https://www.agilis.dating/ai-preferences.yml
  type: AIPreferences
  url: terms/agilis-dating-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agilis-dating/terms/agilis-dating-data-license.yml
  title: provider-authored, verbatim from https://www.agilis.dating/data-license.yml
  type: DataLicense
  url: terms/agilis-dating-data-license.yml
- group: operate
  href: https://artifacts.apis.io/agilis-dating/terms/agilis-dating-sla.yml
  title: provider-authored, verbatim from https://www.agilis.dating/sla.yml
  type: SLA
  url: terms/agilis-dating-sla.yml
- group: company
  title: ''
  type: Website
  url: https://www.agilis.dating/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.agilis.dating/business/developers
- group: start
  title: ''
  type: Portal
  url: https://adportal.agilis.dating
- group: docs
  title: ''
  type: Documentation
  url: https://www.agilis.dating/api-doc
- group: docs
  title: ''
  type: APIReference
  url: https://www.agilis.dating/api-doc
- group: start
  title: ''
  type: GettingStarted
  url: https://www.agilis.dating/api-doc#developerGuideSection
- group: start
  title: ''
  type: SignUp
  url: https://www.agilis.dating/business
- group: start
  title: ''
  type: Login
  url: https://adportal.agilis.dating/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agilis.dating/business/guide/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agilis.dating/business/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agilis.dating/business/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:help@agilis.dating
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.agilis.dating/api-doc/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.agilis.dating/api-doc/roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://status.agilis.dating
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agilisdating
- group: build
  title: ''
  type: Postman
  url: https://raw.githubusercontent.com/agilisdating/agilis-ads-api/main/postman/agilis-ads-api.postman_collection.json
- group: company
  title: ''
  type: Blog
  url: https://www.agilis.dating/insights
- group: company
  title: ''
  type: Newsroom
  url: https://www.agilis.dating/newsroom
- group: build
  title: ''
  type: Examples
  url: https://github.com/agilisdating/agilis-ads-api
created: '2026-11-11'
description: Agilis is a 100% free dating app for meaningful relationships, built and operated by Agilis Dating Ltd, an independent UK company, with no subscriptions, paywalls or premium tiers, on iOS, Android and the web. The Agilis Advertising API lets approved businesses and agencies create and manage Offers and Events shown to members near them, estimate prices, receive signed webhooks and read aggregated results, in Test and Live modes, with official SDKs for Node.js, Python, PHP, .NET, Java, Go and Ruby, a CLI and a remote MCP server. The API gives no access to member profiles, messages or any information that identifies a member.
finops:
- has_sources: true
  method: unmarked
  name: Agilis Finops
  primary_unit: ''
  service_category: ''
  slug: agilis-dating-finops
  template: true
image: https://www.agilis.dating/assets/img/logo.png
json_schemas:
- name: Category
  property_count: 2
  slug: agilis-dating-category
- name: Event
  property_count: 28
  slug: agilis-dating-event
- name: Interest
  property_count: 2
  slug: agilis-dating-interest
- name: OfferAnalytics
  property_count: 9
  slug: agilis-dating-offer-analytics
- name: Offer
  property_count: 22
  slug: agilis-dating-offer
- name: Page
  property_count: 4
  slug: agilis-dating-page
jsonld:
- class_count: 1
  name: Agilis Dating Context
  property_count: 2
  slug: agilis-dating-context
layout: provider
mcp_servers:
- description: Remote MCP server at ads.agilis.dating requiring OAuth; 32 tools listed.
  name: Agilis Advertising API
  slug: agilis-advertising-api
modified: '2026-12-06'
name: Agilis
nav: Providers
network: true
overview: 'Agilis publishes 5 API contracts indexed on the [APIs.io](https://apis.io/) network, including Advertising API: Offers, Advertising API: Events, Advertising API: Webhooks, and 2 more. Tagged areas include Dating, Advertising, Free, United Kingdom, and Advertising API.


  The Agilis catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Agilis'' developer surface includes CLI, changelog, sandbox, authentication, developer portal, documentation, API reference, and 60 more developer resources.'
plans:
- name: Agilis Plans Pricing
  plan_count: 3
  slug: agilis-dating-plans-pricing
- name: Agilis Provider Plans
  plan_count: 3
  slug: agilis-dating-provider-plans
random_paper: 29
rate_limits:
- limit_count: 5
  name: Agilis Provider Rate Limits
  slug: agilis-dating-provider-rate-limits
- limit_count: 2
  name: Agilis Rate Limits
  slug: agilis-dating-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Agilis — derived spectral rules
  rule_count: 73
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 5
  slug: agilis-dating-derived-spectral
- authorship: provider
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Agilis API Rules
  rule_count: 27
  severity_counts:
    error: 20
    hint: 0
    info: 2
    warn: 5
  slug: agilis-dating-rules
score:
  band: exemplar
  composite: 81.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 78.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 81.08
  coverage:
    artifact_dirs: 38
    catalog_earned: 82.6
    catalog_earned_first_party: 12.0
    catalog_gap: 32.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 85.5
    discoverability: 98.3
    operational_transparency: 80.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 81.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agilis-dating/agilis-dating-2026-12-08T091929.png
security:
- kind: authentication
  name: Agilis Authentication
  slug: agilis-dating-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Agilis Domain Security
  slug: agilis-dating-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Agilis Vulnerability Disclosure
  slug: agilis-dating-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Agilis Trust Center
  slug: agilis-dating-trust-center
  summary_line: PCI DSS, GDPR
skill_count: 1
skills:
- name: agilis-dating-create-offer
  slug: agilis-dating-create-offer
  url: https://artifacts.apis.io/agilis-dating/skills/agilis-dating-create-offer.md
slug: agilis-dating
tags:
- Dating
- Advertising
- Free
- United Kingdom
- Advertising API
- Webhook
- MCP
- SDK
website: https://www.agilis.dating/
---
