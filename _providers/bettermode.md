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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 45.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Bettermode''s public GraphQL API for reading and writing community data — spaces, posts, members, reactions, tags, and collections — plus app installation and signed webhooks. Single POST endpoint per '
  name: Bettermode GraphQL API
  slug: bettermode-graphql-api
artifact_total: 10
asyncapis:
- description: ''
  name: Bettermode Webhooks
  slug: bettermode-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/bettermode/plans/bettermode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bettermode-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/bettermode/vendor-facets/bettermode-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/bettermode-vendor-facets.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.bettermode.com/docs/guide/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.bettermode.com/docs/guide/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.bettermode.com/docs/operations/schema/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.bettermode.com/docs/guide/graphql/getting-started/
- group: auth
  href: https://artifacts.apis.io/bettermode/authentication/bettermode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bettermode-authentication.yml
- group: design
  href: https://artifacts.apis.io/bettermode/conventions/bettermode-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bettermode-conventions.yml
- group: operate
  href: https://artifacts.apis.io/bettermode/rate-limits/bettermode-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bettermode-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bettermode/lifecycle/bettermode-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bettermode-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bettermode.com/
- group: design
  href: https://artifacts.apis.io/bettermode/asyncapi/bettermode-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bettermode-webhooks.yml
- group: build
  href: https://artifacts.apis.io/bettermode/packages/bettermode-packages.yml
  title: ''
  type: Packages
  url: packages/bettermode-packages.yml
- group: build
  href: https://artifacts.apis.io/bettermode/packages/bettermode-packages.yml
  title: ''
  type: SDKs
  url: packages/bettermode-packages.yml
- group: build
  href: https://artifacts.apis.io/bettermode/cli/bettermode-cli.yml
  title: ''
  type: CLI
  url: cli/bettermode-cli.yml
- group: design
  href: https://artifacts.apis.io/bettermode/components/bettermode-components.yml
  title: ''
  type: Components
  url: components/bettermode-components.yml
- group: design
  href: https://artifacts.apis.io/bettermode/data-model/bettermode-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bettermode-data-model.yml
- group: agent
  href: https://artifacts.apis.io/bettermode/llms/bettermode-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bettermode-llms.txt
- group: design
  href: https://artifacts.apis.io/bettermode/conformance/bettermode-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bettermode-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://bettermode.com/security
- group: auth
  href: https://artifacts.apis.io/bettermode/security/bettermode-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bettermode-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bettermode/security/bettermode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bettermode-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tribeplatform
- group: company
  title: ''
  type: Blog
  url: https://bettermode.com/blog
- group: operate
  title: ''
  type: Support
  url: https://bettermode.com/hub/knowledge-base
- group: commercial
  title: ''
  type: Pricing
  url: https://bettermode.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://bettermode.com/account/signup
- group: start
  title: ''
  type: Login
  url: https://bettermode.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bettermode.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bettermode.com/legal/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://bettermode.com/
- group: commercial
  href: https://artifacts.apis.io/bettermode/terms/bettermode-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bettermode-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bettermode/privacy/bettermode-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bettermode-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bettermode/compliance/bettermode-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bettermode-compliance.yml
- group: docs
  href: https://artifacts.apis.io/bettermode/ai-preferences/bettermode-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bettermode-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bettermode/data-license/bettermode-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bettermode-data-license.yml
created: '2026-07-17'
description: Bettermode is an all-in-one customer community platform (formerly Tribe) that lets organizations launch branded, no-code communities to turn engagement into measurable retention and growth. It combines discussion forums, Q&A, knowledge base, member directories, events, wishlists, changelogs, and roadmaps with analytics and out-of-the-box integrations (Salesforce, HubSpot, Intercom, Segment). For developers, Bettermode exposes a GraphQL API (US and EU regions), an Apps framework with signed webhooks, embedding and custom-script surfaces, first-party @tribeplatform SDKs/UI kits, and a CLI. More than 50,000 organizations use Bettermode. Backed by Bessemer Venture Partners and CRV.
finops:
- has_sources: true
  method: derived
  name: Bettermode Finops
  primary_unit: subscription
  service_category: ''
  slug: bettermode-finops
  template: false
image: https://bettermode.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bettermode.com over HTTP.
  name: Bettermode MCP Server
  slug: bettermode
modified: '2026-07-18'
name: Bettermode
nav: Providers
network: true
overview: 'Bettermode is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Community, Customer Community, Community Platform, Customer Engagement, and Customer Success.


  The Bettermode catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Bettermode''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, engineering blog, support, and 29 more developer resources.'
plans:
- name: Bettermode Plans Pricing
  plan_count: 6
  slug: bettermode-plans-pricing
- name: Bettermode Price Estimates
  plan_count: 0
  slug: bettermode-price-estimates
random_paper: 27
rate_limits:
- limit_count: 8
  name: Bettermode Rate Limits
  slug: bettermode-rate-limits
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 60.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.95
  coverage:
    artifact_dirs: 30
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 62.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bettermode/bettermode-2026-07-25T202811.png
security:
- kind: authentication
  name: Bettermode Authentication
  slug: bettermode-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Bettermode Domain Security
  slug: bettermode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bettermode Trust Center
  slug: bettermode-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: bettermode
tags:
- Community
- Customer Community
- Community Platform
- Customer Engagement
- Customer Success
- GraphQL
- Webhook
- No-Code
- Software-as-a-Service
- Developers
website: https://bettermode.com/
---
