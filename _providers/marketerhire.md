---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/marketerhire/plans/marketerhire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketerhire-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/marketerhire/rate-limits/marketerhire-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marketerhire-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/marketerhire/security/marketerhire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketerhire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketerhire.com
- group: company
  title: ''
  type: Blog
  url: https://marketerhire.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://marketerhire.com/blog/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://marketerhire.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marketerhire.com/policies/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marketerhire.com/policies/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MarketerHire
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/MarketerHire/mh-brain
- group: start
  title: ''
  type: SignUp
  url: https://app.marketerhire.com/sign-in
- group: operate
  title: ''
  type: FAQ
  url: https://marketerhire.com/faqs/all
- group: company
  title: ''
  type: Careers
  url: https://marketerhire.com/careers
- group: agent
  href: https://artifacts.apis.io/marketerhire/llms/marketerhire-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketerhire-llms.txt
- group: other
  href: https://artifacts.apis.io/marketerhire/privacy/marketerhire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marketerhire-privacy-policy.yml
coverage:
  checked: '2026-08-25'
  detail: MarketerHire sells human marketing talent through a Webflow marketing site and a sign-in-only client app; there is no developer portal, no API reference and no spec at any path or host — api./docs./developers.marketerhire.com resolve only via a wildcard Vercel DNS record and present no valid TLS certificate, and the only first-party HTTP service (BrightMatter, in github.com/MarketerHire/mh-brain) documents no base URL other than http://localhost:8100.
  evidence:
  - status: 404
    url: https://marketerhire.com/openapi.json
  - status: 404
    url: https://marketerhire.com/.well-known/api-catalog
  - status: 404
    url: https://marketerhire.com/llms.txt
  - status: 500
    url: https://app.marketerhire.com/openapi.json
  - status: 200
    url: https://marketerhire.com/pricing
  reason: no-developer-program
  state: none
created: '2026-08-25'
description: MarketerHire is a curated marketing-talent marketplace that matches startups, growth-stage businesses and Fortune 500 brands with pre-vetted senior freelance and fractional marketers — growth marketers, paid-media buyers, SEO and content strategists, email/lifecycle specialists, brand and creative talent — typically within 48 hours, backed by a two-week trial. The company operates a public marketing site and blog on Webflow, a client/talent application at app.marketerhire.com, and a talent portal on talent.marketerhire.com. MarketerHire publishes no public developer program, API reference, or machine-readable API contract; its only public engineering surface is a small GitHub organization, including mh-brain, the source for its internal "BrightMatter" growth-intelligence HTTP service.
image: https://cdn.prod.website-files.com/5ec70e2719e95acb889006a3/6250be9b66c2423cf2d71534_MH-full-logo-lockup-horizontal-on-white.png
layout: provider
modified: '2026-08-25'
name: MarketerHire
nav: Providers
network: true
overview: 'MarketerHire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Talent Marketplace, Freelance, and Recruiting.


  MarketerHire''s developer surface includes engineering blog, pricing, signup flow, FAQ, and 12 more developer resources.'
plans:
- name: MarketerHire Plans Pricing
  plan_count: 0
  slug: marketerhire-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: MarketerHire Rate Limits
  slug: marketerhire-rate-limits
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 14.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marketerhire/marketerhire-2026-09-02T150432.png
security:
- kind: domain-security
  name: MarketerHire Domain Security
  slug: marketerhire-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marketerhire
tags:
- Company
- Marketing
- Talent Marketplace
- Freelance
- Recruiting
- Staffing
- Growth Marketing
- Human Resources
- Marketplace
website: https://marketerhire.com
---
