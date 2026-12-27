---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
  - security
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/carter/plans/carter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/carter/rate-limits/carter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carter/finops/carter-finops.yml
  title: ''
  type: FinOps
  url: finops/carter-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.carters.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carters.com/customerservice/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.carters.com/customerservice/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.carters.com/customerservice/contact-us
- group: company
  title: ''
  type: Newsroom
  url: https://ir.carters.com/news-releases
- group: other
  title: ''
  type: Leadership
  url: https://ir.carters.com/corporate-governance/leadership-team
- group: commercial
  title: Privacy policy states the Global Privacy Control signal is honored ("We will respond to this signal in a frictionless manner")
  type: GlobalPrivacyControl
  url: https://www.carters.com/customerservice/privacy-policy
- group: other
  title: Carter's Privacy Portal (OneTrust web form) for privacy-rights requests
  type: DataSubjectRequest
  url: https://privacyportal.onetrust.com/webform/c8e445f2-2518-4426-b49b-47c75e7fff21/94ab12c1-228a-478d-81a0-5fd4ee246d19
- group: other
  href: https://artifacts.apis.io/carter/regulatory/carter-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/carter-regulatory-posture.yml
- group: auth
  href: https://artifacts.apis.io/carter/security/carter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carter-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/carter/terms/carter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carter/privacy/carter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carter/eligibility/carter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carter/ai-preferences/carter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carter/data-license/carter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carter-data-license.yml
coverage:
  checked: '2026-09-19'
  detail: Carter's sells children's apparel; developer.carters.com has no DNS record, www.carters.com/developers is a genuine 404 behind the Cloudflare challenge, api.carters.com hard-403s every request including a browser-class fetch, no GitHub org, SDK or registry package exists, and the only external programs are a CJ affiliate program and privately negotiated EDI trading-partner guidelines.
  evidence:
  - status: 0
    url: https://developer.carters.com
  - status: 404
    url: https://www.carters.com/developers
  - status: 403
    url: https://api.carters.com/openapi.json
  - status: 404
    url: https://api.github.com/orgs/carters
  reason: not-a-software-company
  state: none
created: '2026-04-19'
description: 'Carter''s, Inc. (NYSE: CRI) is the largest branded marketer of young children''s apparel in the United States, selling the Carter''s, OshKosh B''gosh, Skip Hop and Little Planet brands through its own stores, carters.com and wholesale partners. It is a physical-goods retailer, not a software company, and publishes no developer program: developer.carters.com has no DNS record, www.carters.com/developers is a 404, and api.carters.com — the storefront''s backend host — hard-403s every request. Its only external programs are a CJ affiliate program and privately negotiated EDI trading-partner guidelines. No OpenAPI, AsyncAPI, GraphQL SDL, MCP server, A2A agent card, SDK or package exists, and none has been authored on its behalf; the placeholder "Carter''s API" entry that once stood here has been removed. What it does publish is recorded: a privacy policy with a Global Privacy Control commitment and a OneTrust data-subject request portal, terms, customer service, and its IR newsroom.'
finops:
- has_sources: true
  method: derived
  name: Carter's Finops
  primary_unit: ''
  service_category: Retail
  slug: carter-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carter.png
layout: provider
modified: '2026-09-19'
name: Carter's
nav: Providers
network: true
overview: 'Carter''s is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Children, Apparel, Fortune 1000, and E-Commerce.


  Carter''s'' developer surface includes support and 17 more developer resources.'
plans:
- name: Carter's Plans Pricing
  plan_count: 0
  slug: carter-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Carter's Rate Limits
  slug: carter-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 12.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.13
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carter/carter-2026-06-20T174021.png
security:
- kind: domain-security
  name: Carter's Domain Security
  slug: carter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carter
tags:
- Retail
- Children
- Apparel
- Fortune 1000
- E-Commerce
website: https://www.carters.com
---
