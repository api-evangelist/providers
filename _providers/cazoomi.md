---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  href: https://artifacts.apis.io/cazoomi/plans/cazoomi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cazoomi-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cazoomi/llms/cazoomi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cazoomi-llms.txt
- group: other
  href: https://artifacts.apis.io/cazoomi/hosts/cazoomi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cazoomi-hosts.yml
- group: other
  href: https://artifacts.apis.io/cazoomi/vendors/cazoomi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cazoomi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cazoomi.com/tos
- group: auth
  title: ''
  type: Security
  url: https://www.cazoomi.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cazoomi.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://support.cazoomi.com/hc/en-us/sections/360003708072-Quick-Start
- group: auth
  href: https://artifacts.apis.io/cazoomi/security/cazoomi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cazoomi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cazoomi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.cazoomi.com/hc/en-us/
- group: company
  title: ''
  type: Blog
  url: https://www.cazoomi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cazoomi.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.cazoomi.com/hc/en-us/
- group: start
  title: ''
  type: SignUp
  url: https://syncapps.cazoomi.com/signup
- group: other
  href: https://artifacts.apis.io/cazoomi/privacy/cazoomi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cazoomi-privacy-policy.yml
created: '2026-10-20'
description: Cazoomi provides a Salesforce and NetSuite focused iPaaS called SyncApps, enabling two-way integrations without code between CRM, marketing, and ERP systems. The platform syncs data across Salesforce, NetSuite, Zoho, Mailchimp, HubSpot, Constant Contact and more, automating data flow, reducing manual entry, and improving reporting. It offers a free trial, various pricing plans, and extensive documentation for setup and security.
image: https://www.cazoomi.com/wp-content/uploads/2024/05/Subscriber-Data-Platform.png
layout: provider
modified: '2026-10-20'
name: Cazoomi
nav: Providers
network: true
overview: 'Cazoomi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, iPaaS, Integration, Salesforce, and NetSuite.


  Cazoomi''s developer surface includes getting-started guide, documentation, engineering blog, pricing, support, signup flow, and 10 more developer resources.'
plans:
- name: Cazoomi Plans Pricing
  plan_count: 2
  slug: cazoomi-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 23.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.69
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cazoomi/cazoomi-2026-11-03T123532.png
security:
- kind: domain-security
  name: Cazoomi Domain Security
  slug: cazoomi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cazoomi
tags:
- Company
- iPaaS
- Integration
- Salesforce
- NetSuite
- Marketing
website: https://cazoomi.com/
---
