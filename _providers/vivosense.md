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
- group: other
  href: https://artifacts.apis.io/vivosense/hosts/vivosense-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vivosense-hosts.yml
- group: other
  href: https://artifacts.apis.io/vivosense/vendors/vivosense-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vivosense-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vivosense/security/vivosense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vivosense-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vivosense.com/
- group: company
  title: ''
  type: About
  url: https://www.vivosense.com/about-vivosense
- group: operate
  title: ''
  type: Support
  url: https://www.vivosense.com/vivosense-support
- group: operate
  title: ''
  type: Contact
  url: https://www.vivosense.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.vivosense.com/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vivosense.com/vivosense-privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vivosense/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/VivoSense
created: '2026-12-24'
description: VivoSense, Inc. is a wearable sensor contract research organization (CRO) for clinical trials, headquartered in Newport Coast, California. It delivers digital endpoint infrastructure, scientific expertise and end-to-end digital health technology (DHT) services, helping trial sponsors and CROs design, collect, clean, interpret and deliver insights from wearable and connected-device data through its purpose-built cloud platform. Profile originally surfaced via the API Evangelist harvest backlog (secondary-market listing).
image: https://cms.vivosense.com/wp-content/uploads/2024/06/VS-Home-Hero.webp
layout: provider
modified: '2026-12-24'
name: VivoSense
nav: Providers
network: true
overview: 'VivoSense is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Wearables, Digital Health, and Digital Endpoints.


  VivoSense''s developer surface includes support, engineering blog, and 9 more developer resources.'
plans:
- name: VivoSense Plans Pricing
  plan_count: 0
  slug: vivosense-plans-pricing
random_paper: 34
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 12.1
      score: 6.6
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VivoSense Domain Security
  slug: vivosense-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vivosense
tags:
- Company
- Clinical Trials
- Wearables
- Digital Health
- Digital Endpoints
- Contract Research Organization
- Life Sciences
website: https://www.vivosense.com/
---
