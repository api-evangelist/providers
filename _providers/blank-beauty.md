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
- group: agent
  href: https://artifacts.apis.io/blank-beauty/llms/blank-beauty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blank-beauty-llms.txt
- group: agent
  href: https://artifacts.apis.io/blank-beauty/well-known/blank-beauty-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blank-beauty-well-known.yml
- group: other
  href: https://artifacts.apis.io/blank-beauty/hosts/blank-beauty-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blank-beauty-hosts.yml
- group: other
  href: https://artifacts.apis.io/blank-beauty/vendors/blank-beauty-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blank-beauty-vendors.yml
- group: auth
  href: https://artifacts.apis.io/blank-beauty/security/blank-beauty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blank-beauty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blankbeauty.com/
- group: company
  title: ''
  type: Blog
  url: https://blankbeauty.com/blogs/articles/about-us-blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blankbeauty.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blankbeauty.com/policies/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://blankbeauty.com/pages/contact
- group: company
  title: ''
  type: AboutUs
  url: https://blankbeauty.com/pages/about-us
- group: commercial
  href: https://artifacts.apis.io/blank-beauty/terms/blank-beauty-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blank-beauty-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blank-beauty/privacy/blank-beauty-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blank-beauty-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blank-beauty/eligibility/blank-beauty-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blank-beauty-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blank-beauty/ai-preferences/blank-beauty-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blank-beauty-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blank-beauty/data-license/blank-beauty-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blank-beauty-data-license.yml
coverage:
  checked: '2026-09-29'
  detail: The provider's site serves only JavaScript‑rendered pages with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://blankbeauty.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-29'
description: Blank Beauty is a direct-to-consumer nail polish brand offering cruelty‑free, vegan, and customizable nail products. Founded to provide high‑quality, affordable polish with a focus on sustainability, the company operates an online storefront, a custom‑color creation tool, and a subscription service. It serves a global customer base through its e‑commerce site and social media channels, emphasizing community engagement and innovative product launches.
image: http://blankbeauty.com/cdn/shop/files/Logo.png?v=1663750874
layout: provider
modified: '2026-09-29'
name: Blank Beauty
nav: Providers
network: true
overview: 'Blank Beauty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beauty, Nail Polish, E-Commerce, and Vegan.


  Blank Beauty''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.56
  coverage:
    artifact_dirs: 20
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.6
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
screenshot: https://apis.io/screenshots/blank-beauty/blank-beauty-2026-11-03T121856.png
security:
- kind: domain-security
  name: Blank Beauty Domain Security
  slug: blank-beauty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blank-beauty
tags:
- Company
- Beauty
- Nail Polish
- E-Commerce
- Vegan
website: https://blankbeauty.com/
---
