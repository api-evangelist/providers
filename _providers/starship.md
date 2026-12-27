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
  href: https://artifacts.apis.io/starship/security/starship-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starship-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.starship.xyz/
- group: company
  title: ''
  type: About
  url: https://www.starship.xyz/about/
- group: company
  title: ''
  type: Blog
  url: https://www.starship.xyz/newsroom/
- group: company
  title: ''
  type: Press
  url: https://www.starship.xyz/press/
- group: operate
  title: ''
  type: Support
  url: https://www.starship.xyz/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://www.starship.xyz/faq/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/starship-technologies
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.starship.xyz/legal-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.starship.xyz/privacy/
- group: company
  title: ''
  type: Careers
  url: https://www.starship.xyz/careers/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/starship-stock
- group: agent
  href: https://artifacts.apis.io/starship/llms/starship-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/starship-llms.txt
- group: commercial
  href: https://artifacts.apis.io/starship/plans/starship-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/starship-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/starship/rate-limits/starship-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/starship-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/starship/terms/starship-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/starship-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/starship/privacy/starship-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/starship-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/starship/eligibility/starship-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/starship-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/starship/ai-preferences/starship-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/starship-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/starship/data-license/starship-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/starship-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: Starship's Delivery Apps page states its APIs create delivery jobs, load robots and return status updates, but the "full developer toolkit, documentation and support" it names is released only after a commercial conversation via business@starship.co — the 43-page site sitemap contains no developer, docs, reference or pricing page at all.
  evidence:
  - status: 200
    url: https://www.starship.xyz/delivery-apps/
  - status: 200
    url: https://www.starship.xyz/page-sitemap.xml
  - status: 404
    url: https://api.starship.xyz/openapi.json
  - status: 404
    url: https://api.starship.xyz/graphql
  - status: 404
    url: https://www.starship.xyz/.well-known/agent-card.json
  reason: sales-gate
  state: gated
created: '2026-08-29'
description: 'Starship Technologies is an autonomous last-mile delivery company that operates a global fleet of self-driving, sidewalk-going delivery robots. Founded in 2014 by Skype co-founders Ahti Heinla and Janus Friis, the company runs commercial robot delivery on university campuses, in residential neighborhoods, on industrial sites and for grocery and restaurant partners across the United States, the United Kingdom, Estonia, Finland, Germany and Denmark, and has completed more than 10 million autonomous deliveries. Its commercial product, Delivery by Starship, is a delivery-as-a-service offering that partners integrate into their own ordering apps: Starship states that its APIs let a partner create delivery jobs, load robots, obtain status updates and handle delivery cancellations, backed by a developer toolkit, documentation, ready-made components and support. That developer surface is not published to the open web — Starship provides it to partners after a commercial conversation
  via business@starship.co, so no public specification, reference or portal exists to profile.'
image: https://www.starship.xyz/wp-content/uploads/2024/11/cropped-Starship_app_icon_ios_1024-1-192x192.png
layout: provider
modified: '2026-08-29'
name: Starship Technologies
nav: Providers
network: true
overview: 'Starship Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Autonomous Vehicles, Last Mile Delivery, and Logistics.


  Starship Technologies'' developer surface includes engineering blog, support, FAQ, and 17 more developer resources.'
plans:
- name: Starship Technologies Plans Pricing
  plan_count: 0
  slug: starship-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Starship Technologies Rate Limits
  slug: starship-rate-limits
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.49
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/starship/starship-2026-09-02T160810.png
security:
- kind: domain-security
  name: Starship Technologies Domain Security
  slug: starship-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: starship
tags:
- Company
- Robotics
- Autonomous Vehicles
- Last Mile Delivery
- Logistics
- Food Delivery
- Grocery
- Delivery as a Service
website: https://www.starship.xyz/
---
