---
access_model:
  confidence: high
  label: Contact Sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.fireflyon.com/contact
  - https://www.fireflyon.com/advertising-solutions
  - https://www.fireflyon.com/pricing
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/firefly/plans/firefly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firefly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/firefly/rate-limits/firefly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/firefly-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://fireflyon.com
- group: company
  title: ''
  type: Blog
  url: https://fireflyon.com/blog
- group: operate
  title: ''
  type: Support
  url: https://fireflyon.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fireflyon.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fireflyon.com/advertising-terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/firefly/security/firefly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firefly-domain-security.yml
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.fireflyon.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://app.fireflyon.com
- group: agent
  href: https://artifacts.apis.io/firefly/well-known/firefly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firefly-well-known.yml
- group: other
  href: https://artifacts.apis.io/firefly/well-known/firefly-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/firefly-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/firefly/authentication/firefly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/firefly-authentication.yml
- group: auth
  href: https://artifacts.apis.io/firefly/scopes/firefly-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/firefly-scopes.yml
- group: design
  href: https://artifacts.apis.io/firefly/conformance/firefly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firefly-conformance.yml
- group: design
  href: https://artifacts.apis.io/firefly/lifecycle/firefly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/firefly-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/firefly/llms/firefly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firefly-llms.txt
- group: commercial
  href: https://artifacts.apis.io/firefly/terms/firefly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/firefly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/firefly/privacy/firefly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/firefly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/firefly/eligibility/firefly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/firefly-eligibility.yml
coverage:
  checked: '2026-08-12'
  detail: Firefly ships no developer site of its own — fireflyon.com/developers, /api, /docs and /pricing all 404 and its 90-URL sitemap contains no reference page — and the only live Firefly API host, the advertiser-dashboard gateway app-gw.api.fireflyon.com, answers 404 text/plain to every unauthenticated path including /openapi.json; the integration surface a buyer actually programs against is Firefly's inventory listed inside third-party DOOH SSPs (Place Exchange, Vistar Media, Hivestack, Broadsign, VIOOH), whose OpenRTB contracts belong to those platforms rather than to Firefly.
  evidence:
  - status: 404
    url: https://app-gw.api.fireflyon.com/openapi.json
  - status: 404
    url: https://www.fireflyon.com/developers
  - status: 200
    url: https://www.fireflyon.com/sitemap.xml
  - status: 200
    url: https://www.fireflyon.com/advertising-solutions
  - status: 200
    url: https://auth.fireflyon.com/.well-known/openid-configuration
  reason: marketplace-only
  state: gated
created: '2026-07-17'
description: Firefly Systems Inc. is a data-first moving out-of-home (mOOH) advertising network that turns taxis, rideshare vehicles, and other mobility assets into digital and static advertising surfaces across 15+ major North American markets and several countries. Its network of tens of thousands of GPS-connected screens delivers geo-targeted, contextual, and programmatic digital out-of-home (DOOH) campaigns with advanced tracking, attribution, and measurement. Firefly offers digital and static car tops, full and partial car wraps, in-car TaxiTV, around-car activations, and experiential LED and hologram truck formats. Programmatic demand reaches Firefly inventory through third-party DOOH supply-side platforms rather than a Firefly endpoint — its own advertising-solutions page names Place Exchange, Vistar Media, Hivestack and Broadsign, alongside a VIOOH integration, and supports Programmatic Guaranteed and open-marketplace deals. The company is backed by investors including 500 Global,
  Andreessen Horowitz (a16z), and GV (Google Ventures).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/firefly.png
layout: provider
modified: '2026-08-12'
name: Firefly
nav: Providers
network: true
overview: 'Firefly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Digital Out Of Home, Mobility, and AdTech.


  Firefly''s developer surface includes engineering blog, support, authentication, and 17 more developer resources.'
plans:
- name: Firefly Plans Pricing
  plan_count: 0
  slug: firefly-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Firefly Rate Limits
  slug: firefly-rate-limits
scopes:
- name: Firefly Scopes
  scope_count: 14
  slug: firefly-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 19.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.37
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 21.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/firefly/firefly-2026-07-25T214553.png
security:
- kind: authentication
  name: Firefly Authentication
  slug: firefly-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Firefly Domain Security
  slug: firefly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: firefly
tags:
- Company
- Advertising
- Digital Out Of Home
- Mobility
- AdTech
- Marketing
- Measurements
- Programmatic Advertising
website: https://fireflyon.com
---
