---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://awolvision.com/blogs/news.atom
- group: agent
  href: https://artifacts.apis.io/awolvision/llms/awolvision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/awolvision-llms.txt
- group: agent
  href: https://artifacts.apis.io/awolvision/well-known/awolvision-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/awolvision-well-known.yml
- group: other
  href: https://artifacts.apis.io/awolvision/hosts/awolvision-hosts.yml
  title: ''
  type: Hosts
  url: hosts/awolvision-hosts.yml
- group: other
  href: https://artifacts.apis.io/awolvision/vendors/awolvision-vendors.yml
  title: ''
  type: Vendors
  url: vendors/awolvision-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://awolvision.com/pages/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.awolvision.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://awolvision.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://awolvision.com/blogs/news
- group: company
  title: ''
  type: Blog
  url: https://awolvision.com/blogs/blog
- group: auth
  href: https://artifacts.apis.io/awolvision/security/awolvision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awolvision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://awolvision.com
- group: commercial
  href: https://artifacts.apis.io/awolvision/terms/awolvision-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/awolvision-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/awolvision/privacy/awolvision-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/awolvision-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/awolvision/eligibility/awolvision-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/awolvision-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/awolvision/ai-preferences/awolvision-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/awolvision-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/awolvision/data-license/awolvision-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/awolvision-data-license.yml
coverage:
  checked: 2026-09-27
  detail: The GraphQL endpoint appears to be a generic Shopify storefront API, not owned by Awolvision.
  evidence:
  - status: 200
    url: https://awolvision.com/api/graphql
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Awolvision designs and sells premium home theater projectors and accessories, offering 4K laser UST projectors, high‑gain screens, and related solutions for cinematic home entertainment. The company operates an e‑commerce site showcasing product lines like Aetherion, LuxVision, and Valerion, providing detailed specs, purchase options, and support resources for consumers and dealers.
image: http://awolvision.com/cdn/shop/files/AWOL_LOGO-150x150.png?v=1780293093
layout: provider
modified: '2026-10-06'
name: Awolvision
nav: Providers
network: true
overview: 'Awolvision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home-Theater, Projectors, E-Commerce, and Consumer Electronics.


  Awolvision''s developer surface includes support, engineering blog, and 15 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.67
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/awolvision/awolvision-2026-10-11T101222.png
security:
- kind: domain-security
  name: Awolvision Domain Security
  slug: awolvision-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: awolvision
tags:
- Company
- Home-Theater
- Projectors
- E-Commerce
- Consumer Electronics
website: https://awolvision.com
---
