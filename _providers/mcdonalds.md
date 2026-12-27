---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: McDonald's does not expose a public, self-service API. Ordering, delivery integration, menu data, loyalty, and restaurant information flow through bilateral partner integrations rather than open devel
  name: McDonald's API
  slug: mcdonalds-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/mcdonalds/llms/mcdonalds-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcdonalds-llms.txt
- group: other
  href: https://artifacts.apis.io/mcdonalds/hosts/mcdonalds-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcdonalds-hosts.yml
- group: build
  href: https://artifacts.apis.io/mcdonalds/integrations/mcdonalds-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mcdonalds-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mcdonalds/vendors/mcdonalds-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcdonalds-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mcdonalds/security/mcdonalds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcdonalds-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mcdonalds.com
- group: other
  title: ''
  type: Corporate
  url: https://corporate.mcdonalds.com
- group: company
  title: ''
  type: Blog
  url: https://medium.com/mcdonalds-technical-blog
- group: commercial
  href: https://artifacts.apis.io/mcdonalds/plans/mcdonalds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcdonalds-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mcdonalds/rate-limits/mcdonalds-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mcdonalds-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mcdonalds/finops/mcdonalds-finops.yml
  title: ''
  type: FinOps
  url: finops/mcdonalds-finops.yml
created: '2026-03-21'
description: McDonald's is the world's leading global foodservice retailer, operating and franchising fast food restaurants serving hamburgers, chicken, breakfast items, soft drinks, milkshakes, and desserts in countries around the world. McDonald's does not operate a public developer program or publish open API documentation. Its digital surface — the Global Mobile App, MyMcDonald's Rewards loyalty, mobile order & pay, kiosks, and drive-thru personalization — runs on internal platforms, and integrations with delivery marketplaces (DoorDash, Uber Eats, Grubhub) and technology partners (Google Cloud, Dynamic Yield) are bilateral and gated to approved partners and franchisees.
finops:
- has_sources: true
  method: generated
  name: McDonald's Finops
  primary_unit: ''
  service_category: Restaurant / Marketplace Integration
  slug: mcdonalds-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mcdonalds.png
layout: provider
modified: '2026-06-02'
name: McDonald's
nav: Providers
network: true
overview: 'McDonald''s is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Delivery, Fast Food, Loyalty, Mobile Ordering, and Ordering.


  McDonald''s'' developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: McDonald's Plans Pricing
  plan_count: 1
  slug: mcdonalds-plans-pricing
press:
- date: ''
  title: 'Where Innovation Meets Scale: An Update on McDonald''s ...'
  url: https://corporate.mcdonalds.com/corpmcd/our-stories/article/digitizing-the-arches.html
- date: ''
  title: Dec 6, 2023
  url: https://www.googlecloudpresscorner.com/2023-12-06-McDonalds-and-Google-Cloud-Announce-Strategic-Partnership-to-Connect-Latest-Cloud-Technology-and-Apply-Generative-AI-Solutions-Across-its-Restaurants-Worldwide
- date: ''
  title: McDonald's Gives Its Restaurants an AI Makeover
  url: https://www.wsj.com/articles/mcdonalds-gives-its-restaurants-an-ai-makeover-2134f01e
- date: ''
  title: Optimising McDonald's global AI Strategy
  url: https://expleo.com/global/en/case-studies/optimising-mcdonalds-global-ai-strategy/
- date: ''
  title: McDonald's is experimenting with AI in ways that could ...
  url: https://www.facebook.com/masslive/posts/mcdonalds-is-experimenting-with-ai-in-ways-that-could-change-your-drive-thru-exp/1330329255807686/
random_paper: 29
rate_limits:
- limit_count: 1
  name: McDonald's Rate Limits
  slug: mcdonalds-rate-limits
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.44
  coverage:
    artifact_dirs: 15
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcdonalds/mcdonalds-2026-06-20T185057.png
security:
- kind: domain-security
  name: McDonald's Domain Security
  slug: mcdonalds-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mcdonalds
tags:
- Delivery
- Fast Food
- Loyalty
- Mobile Ordering
- Ordering
- Restaurant
- Fortune 500
website: https://www.mcdonalds.com
---
