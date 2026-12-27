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
- group: auth
  href: https://artifacts.apis.io/discovercloud/security/discovercloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/discovercloud-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/discovercloud/llms/discovercloud-llms.txt
  title: DiscoverCloud llms.txt
  type: LLMsTxt
  url: llms/discovercloud-llms.txt
- group: commercial
  href: https://artifacts.apis.io/discovercloud/plans/discovercloud-plans-pricing.yml
  title: DiscoverCloud Plans and Pricing
  type: Plans
  url: plans/discovercloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/discovercloud/rate-limits/discovercloud-rate-limits.yml
  title: DiscoverCloud Rate Limits
  type: RateLimits
  url: rate-limits/discovercloud-rate-limits.yml
- group: company
  title: DiscoverCloud Website
  type: Website
  url: https://www.discovercloud.com/
- group: company
  title: About Us
  type: About
  url: https://www.discovercloud.com/about-us
- group: start
  title: Become a Vendor
  type: SignUp
  url: https://www.discovercloud.com/become-a-vendor
- group: docs
  title: Knowledge Base
  type: Documentation
  url: https://www.discovercloud.com/knowledge-base
- group: company
  title: Blog
  type: Blog
  url: https://www.discovercloud.com/blog/
- group: operate
  title: Contact Us
  type: Contact
  url: https://www.discovercloud.com/contact-us
- group: operate
  title: Contact DiscoverCloud Support
  type: Support
  url: https://www.discovercloud.com/contact-us
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://www.discovercloud.com/terms-of-use
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.discovercloud.com/privacy-policy
- group: other
  title: DiscoverCloud on X
  type: X
  url: https://twitter.com/discover_cloud
- group: company
  title: DiscoverCloud on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/chekkt
- group: company
  title: DiscoverCloud on Facebook
  type: Facebook
  url: https://www.facebook.com/DiscoverCloud
- group: commercial
  href: https://artifacts.apis.io/discovercloud/terms/discovercloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/discovercloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/discovercloud/privacy/discovercloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/discovercloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/discovercloud/eligibility/discovercloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/discovercloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/discovercloud/ai-preferences/discovercloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/discovercloud-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/discovercloud/data-license/discovercloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/discovercloud-data-license.yml
coverage:
  checked: '2026-09-06'
  detail: 'DiscoverCloud is a B2B software-review marketplace with no developer program of any kind: there is no api./docs./developers. subdomain (all NXDOMAIN), no GitHub organization, no package on npm, PyPI, RubyGems or crates.io, and every conventional spec and /.well-known/ path on www.discovercloud.com — /openapi.json, /swagger.json, /api-docs, /graphql, /llms.txt, /.well-known/security.txt, /.well-known/agent-card.json — is swallowed by the ASP.NET catch-all 302 to /pagenotfound; the only JSON surface on the host is the unauthenticated, undocumented ASP.NET Web API under /api/ that its own Angular front-end calls, which exposes no swagger, no /Help page and no reference.'
  evidence:
  - status: 302
    url: https://www.discovercloud.com/openapi.json
  - status: 302
    url: https://www.discovercloud.com/swagger/docs/v1
  - status: 302
    url: https://www.discovercloud.com/.well-known/agent-card.json
  - status: 302
    url: https://www.discovercloud.com/llms.txt
  - status: 404
    url: https://www.discovercloud.com/api/swagger.json
  - status: 0
    url: https://api.discovercloud.com/
  reason: no-developer-program
  state: none
created: '2026-03-24'
description: Discover the best SaaS solutions and B2B services on the DiscoverCloud. Our B2B marketplace features an ever-growing number of SaaS solutions and outsourced services. Operated by Chekkt Limited, DiscoverCloud aggregates crowd-sourced ratings and reviews across software categories including CRM, Project Management, Marketing Automation, Business Intelligence, eCommerce, Invoicing, Help Desk, and Security.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/discovercloud.png
layout: provider
modified: '2026-09-06'
name: DiscoverCloud
nav: Providers
network: true
overview: 'DiscoverCloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Services, Marketplace, Software-as-a-Service, Software Discovery, and Reviews.


  DiscoverCloud''s developer surface includes signup flow, documentation, engineering blog, support, and 17 more developer resources.'
plans:
- name: DiscoverCloud Plans Pricing
  plan_count: 0
  slug: discovercloud-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: DiscoverCloud Rate Limits
  slug: discovercloud-rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.17
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/discovercloud/discovercloud-2026-06-20T180041.png
security:
- kind: domain-security
  name: DiscoverCloud Domain Security
  slug: discovercloud-domain-security
  summary_line: TLSv1.3
slug: discovercloud
tags:
- Cloud Services
- Marketplace
- Software-as-a-Service
- Software Discovery
- Reviews
- Business Software
website: https://www.discovercloud.com/
---
