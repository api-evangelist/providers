---
access_model:
  confidence: medium
  label: Paid, self-service product signup; no public API
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://socialsignin.com/go
  - https://socialsignin.com/go/checkout/
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/socialsignin/rate-limits/socialsignin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/socialsignin-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/socialsignin/security/socialsignin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialsignin-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/socialsignin/llms/socialsignin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialsignin-llms.txt
- group: commercial
  href: https://artifacts.apis.io/socialsignin/plans/socialsignin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socialsignin-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/socialsignin/conformance/socialsignin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/socialsignin-conformance.yml
- group: auth
  href: https://artifacts.apis.io/socialsignin/conformance/socialsignin-conformance.yml
  title: ''
  type: Compliance
  url: conformance/socialsignin-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://socialsignin.com/
- group: company
  title: ''
  type: About
  url: https://socialsignin.com/about
- group: docs
  title: ''
  type: Documentation
  url: https://socialsigninwifi.zendesk.com/hc/en-us
- group: operate
  title: ''
  type: FAQ
  url: https://socialsigninwifi.zendesk.com/hc/en-us/articles/47737919206427-FAQs
- group: build
  title: ''
  type: Integrations
  url: https://socialsignin.com/resources/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://socialsignin.com/go
- group: start
  title: ''
  type: SignUp
  url: https://socialsignin.com/go/checkout/
- group: company
  title: ''
  type: Blog
  url: https://socialsignin.com/articles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://socialsign.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socialsignin.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://socialsignin.com/contact
- group: start
  title: ''
  type: Login
  url: https://c.socialsign.in/client/
- group: company
  title: ''
  type: Partners
  url: https://socialsignin.com/partners
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/socialsign-in
- group: commercial
  href: https://artifacts.apis.io/socialsignin/terms/socialsignin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/socialsignin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/socialsignin/privacy/socialsignin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/socialsignin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/socialsignin/eligibility/socialsignin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/socialsignin-eligibility.yml
coverage:
  checked: '2026-08-12'
  detail: 'SocialSign.in serves a live JSON API root at https://c.socialsign.in/api/ — it returns 200 with the placeholder body "API index" and every unknown child path answers application/json {"error": "page not found"} — but it sits inside the authenticated customer console at c.socialsign.in/client/, the 26-page public sitemap contains no developer or reference page, and the only programmatic capabilities the company names ("Advanced integrations", "Data mart") are features of the unpriced Enterprise tier.'
  evidence:
  - status: 200
    url: https://c.socialsign.in/api/
  - status: 404
    url: https://c.socialsign.in/api/v1
  - status: 200
    url: https://c.socialsign.in/client/
  - status: 404
    url: https://socialsignin.com/openapi.json
  - status: 200
    url: https://socialsignin.com/sitemap-pages.xml
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: 'SocialSign.in is a guest WiFi marketing platform that turns venue Wi-Fi login into a customer-acquisition and engagement channel. When guests connect to free Wi-Fi through branded splash pages, the platform captures opt-in contact data (email, phone, profile), measures visit frequency and dwell time, and syncs profiles to CRM and email/SMS marketing tools to trigger targeted campaigns across retail, hospitality, sports and entertainment, healthcare, and commercial real estate venues. It sells two products: the enterprise platform, sold through a contact-sales motion, and SocialSign.in Go, a self-serve packaged version with published per-location pricing. The company publishes no developer portal, no API reference, and no machine-readable specification of any kind; its product documentation lives in a public Zendesk help center covering portal setup and CRM/ESP connector configuration rather than any programmable interface. A JSON-emitting API root does exist at c.socialsign.in/api/
  inside the authenticated customer console, and the Enterprise tier advertises "Advanced integrations" and a "Data mart", but neither is documented publicly.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/socialsignin.png
layout: provider
modified: '2026-08-12'
name: SocialSign.in
nav: Providers
network: true
overview: 'SocialSign.in is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Guest WiFi, WiFi Marketing, Captive Portal, and Customer Data Platform.


  SocialSign.in''s developer surface includes documentation, FAQ, pricing, signup flow, engineering blog, support, and 17 more developer resources.'
plans:
- name: SocialSign.in Plans Pricing
  plan_count: 3
  slug: socialsignin-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: SocialSign.in Rate Limits
  slug: socialsignin-rate-limits
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 26.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.29
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 27.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/socialsignin/socialsignin-2026-09-02T160036.png
security:
- kind: domain-security
  name: SocialSign.in Domain Security
  slug: socialsignin-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: socialsignin
tags:
- Company
- Guest WiFi
- WiFi Marketing
- Captive Portal
- Customer Data Platform
- Location Analytics
- Retail Media
- Marketing
website: https://socialsignin.com/
---
