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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/10percenthappier-com/hosts/10percenthappier-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/10percenthappier-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/10percenthappier-com/vendors/10percenthappier-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/10percenthappier-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meditatehappier.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.meditatehappier.com/
- group: start
  title: ''
  type: SignUp
  url: https://my.meditatehappier.com/redeem/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meditatehappier.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.meditatehappier.com/ua-lander-cms/media
- group: start
  title: ''
  type: GettingStarted
  url: https://www.meditatehappier.com/support/support-category/getting-started
- group: auth
  href: https://artifacts.apis.io/10percenthappier-com/security/10percenthappier-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/10percenthappier-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://10percenthappier.com/
- group: commercial
  href: https://artifacts.apis.io/10percenthappier-com/terms/10percenthappier-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/10percenthappier-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/10percenthappier-com/eligibility/10percenthappier-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/10percenthappier-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/10percenthappier-com/ai-preferences/10percenthappier-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/10percenthappier-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/10percenthappier-com/data-license/10percenthappier-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/10percenthappier-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://10percenthappier.com/
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: 10percenthappier is a mindfulness and meditation platform offering personalized meditation experiences. The company provides a subscription-based app that adapts to users' needs, offering courses, guided meditations, and tools for mental well-being. Backed by Techstars, it focuses on integrating mindfulness into daily life through a flexible, user‑centric approach.
image: https://cdn.prod.website-files.com/6611724b5b44cc23c5935b60/66d9ef0f4554888d0a7e12c1_70d8e5dd9ea09d3b2919c0978fcc268a_OG1.webp
layout: provider
modified: '2026-10-24'
name: 10percenthappier
nav: Providers
network: true
overview: '10percenthappier is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mindfulness, Meditation, Health Tech, and Subscription.


  10percenthappier''s developer surface includes support, signup flow, getting-started guide, and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.28
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/10percenthappier-com/10percenthappier-com-2026-11-03T120056.png
security:
- kind: domain-security
  name: 10percenthappier Domain Security
  slug: 10percenthappier-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 10percenthappier-com
tags:
- Company
- Mindfulness
- Meditation
- Health Tech
- Subscription
website: https://10percenthappier.com/
---
