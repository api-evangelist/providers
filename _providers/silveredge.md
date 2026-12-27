---
access_model:
  confidence: medium
  label: Partner
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://docs.prebid.org/dev-docs/bidders/silverpush.html
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Silverpush's first-party programmatic bid endpoint, registered upstream in the Prebid ecosystem under the bidder code "silverpush" and maintained from prebid@silverpush.co. It speaks OpenRTB over HTTP
  name: Silverpush Prebid Bidder (Chocolate Ad Exchange)
  slug: silverpush-prebid-bidder-chocolate-ad-exchange
artifact_total: 6
common:
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/prebid/prebid-server/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://silverpush.co
- group: start
  title: ''
  type: Portal
  url: https://chocolateplatform.com/
- group: docs
  title: ''
  type: Documentation
  url: https://chocolateplatform.com/download-sdk
- group: docs
  title: ''
  type: APIReference
  url: https://docs.prebid.org/dev-docs/bidders/silverpush.html
- group: operate
  title: ''
  type: Support
  url: https://silverpush.co/contact/
- group: company
  title: ''
  type: Blog
  url: https://silverpush.co/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SilverPush
- group: start
  title: ''
  type: SignUp
  url: https://chocolateplatform.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://silverpush.co/terms-services/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://silverpush.co/privacy-policy/
- group: docs
  href: https://artifacts.apis.io/silveredge/json-schema/silveredge-prebid-bidder-params.json
  title: ''
  type: JSONSchema
  url: json-schema/silveredge-prebid-bidder-params.json
- group: build
  href: https://artifacts.apis.io/silveredge/packages/silveredge-packages.yml
  title: ''
  type: Packages
  url: packages/silveredge-packages.yml
- group: auth
  href: https://artifacts.apis.io/silveredge/authentication/silveredge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/silveredge-authentication.yml
- group: design
  href: https://artifacts.apis.io/silveredge/conventions/silveredge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/silveredge-conventions.yml
- group: design
  href: https://artifacts.apis.io/silveredge/conformance/silveredge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/silveredge-conformance.yml
- group: auth
  href: https://artifacts.apis.io/silveredge/conformance/silveredge-conformance.yml
  title: ''
  type: Compliance
  url: conformance/silveredge-conformance.yml
- group: design
  href: https://artifacts.apis.io/silveredge/lifecycle/silveredge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/silveredge-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/silveredge/security/silveredge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silveredge-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/silveredge/plans/silveredge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/silveredge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/silveredge/rate-limits/silveredge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/silveredge-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/silveredge/llms/silveredge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/silveredge-llms.txt
- group: commercial
  href: https://artifacts.apis.io/silveredge/terms/silveredge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/silveredge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/silveredge/privacy/silveredge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/silveredge-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/silveredge/eligibility/silveredge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/silveredge-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/silveredge/ai-preferences/silveredge-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/silveredge-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/silveredge/data-license/silveredge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/silveredge-data-license.yml
created: '2026-07-17'
description: 'Silveredge is SilverEdge Technologies, the operating entity behind the Silverpush brand — an AI-powered contextual intelligence and video advertising company backed by 500 Global, whose corporate site is silverpush.co. Silverpush sells Mirrors, a contextual intelligence suite for brand-safe video advertising across YouTube, CTV, TikTok, Meta and the open web, and Parallels, a moment-marketing platform. It also operates Chocolate Platform (chocolateplatform.com), the mobile video SSP it acquired with Vdopia, which is publicly branded "Chocolate Platform by SilverPush". Its machine-readable API surface is programmatic rather than REST: Silverpush maintains a first-party OpenRTB bid endpoint registered upstream in Prebid Server and Prebid.js under the bidder code "silverpush", with a published JSON Schema for its bid parameters and a maintainer address of prebid@silverpush.co. Chocolate also documents a first-party mobile mediation SDK for Android, iOS, Unity, Xamarin, Cordova
  and Cocos2d-x, with public sample apps on GitHub — though every distribution channel that surface advertises now fails to resolve. There is no public REST API, OpenAPI, developer portal, MCP server, agent card or /.well-known discovery surface on any host this company controls.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/silveredge.png
json_schemas:
- name: Silverpush OpenRTB Bidder Adapter
  property_count: 2
  slug: silveredge-prebid-bidder-params
layout: provider
modified: '2026-08-12'
name: Silveredge
nav: Providers
network: true
overview: 'Silveredge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Contextual Intelligence, and Artificial Intelligence.


  Silveredge''s developer surface includes developer portal, documentation, API reference, support, engineering blog, signup flow, authentication, and 20 more developer resources.'
plans:
- name: Silveredge Plans Pricing
  plan_count: 0
  slug: silveredge-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Silveredge Rate Limits
  slug: silveredge-rate-limits
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 29.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.63
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.4
    catalog_earned_first_party: 0.0
    catalog_gap: 72.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 14.9
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 30.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: coppa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/silveredge/silveredge-2026-09-02T155508.png
security:
- kind: authentication
  name: Silveredge Authentication
  slug: silveredge-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Silveredge Domain Security
  slug: silveredge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: silveredge
tags:
- Company
- Advertising
- AdTech
- Contextual Intelligence
- Artificial Intelligence
- Video Advertising
- Marketing
- Programmatic Advertising
- OpenRTB
- Prebid
- Supply Side Platform
- CTV
- Mobile Advertising
- Brand Safety
website: https://silverpush.co
---
