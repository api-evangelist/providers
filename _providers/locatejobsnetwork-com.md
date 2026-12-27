---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/locatejobsnetwork-com/plans/locatejobsnetwork-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/locatejobsnetwork-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/locatejobsnetwork-com/llms/locatejobsnetwork-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/locatejobsnetwork-com-llms.txt
- group: other
  href: https://artifacts.apis.io/locatejobsnetwork-com/hosts/locatejobsnetwork-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/locatejobsnetwork-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/locatejobsnetwork-com/vendors/locatejobsnetwork-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/locatejobsnetwork-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://locatejobsnetwork.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://locatejobsnetwork.com/privacy
- group: auth
  href: https://artifacts.apis.io/locatejobsnetwork-com/security/locatejobsnetwork-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/locatejobsnetwork-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://locatejobsnetwork.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://locatejobsnetwork.com/pricing
created: '2026-11-17'
description: Locate Jobs Network, founded in 2006, operates a niche job board network connecting employers with verified candidates across specialized sectors. The platform emphasizes verified listings, diversity hiring, and compliance with regulations such as VEVRAA and OFCCP. It offers pricing plans for individual job posts and bulk hiring, and provides tools for agencies and compliance management. The service aims to eliminate ghost jobs and improve hiring outcomes for both employers and job seekers.
image: https://locatejobsnetwork.com/og.png
layout: provider
modified: '2026-11-17'
name: Locate Jobs Network
nav: Providers
network: true
overview: 'Locate Jobs Network is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Recruiting, Diversity, and Compliance.


  Locate Jobs Network''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: Locate Jobs Network Plans Pricing
  plan_count: 3
  slug: locatejobsnetwork-com-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance: null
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
screenshot: https://apis.io/screenshots/locatejobsnetwork-com/locatejobsnetwork-com-2026-12-08T225129.png
security:
- kind: domain-security
  name: Locate Jobs Network Domain Security
  slug: locatejobsnetwork-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: locatejobsnetwork-com
tags:
- Company
- Job
- Recruiting
- Diversity
- Compliance
website: https://locatejobsnetwork.com/
---
