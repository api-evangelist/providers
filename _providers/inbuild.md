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
api_count: 1
apis:
- description: inBuild provides AI-powered invoice processing APIs for construction industry integrations.
  name: inBuild API
  slug: inbuild-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/inbuild/plans/inbuild-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inbuild-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/inbuild/llms/inbuild-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inbuild-llms.txt
- group: other
  href: https://artifacts.apis.io/inbuild/hosts/inbuild-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inbuild-hosts.yml
- group: other
  href: https://artifacts.apis.io/inbuild/vendors/inbuild-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inbuild-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.inbuild.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.inbuild.ai/get-started
- group: auth
  href: https://artifacts.apis.io/inbuild/security/inbuild-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inbuild-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inbuild.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.inbuild.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.inbuild.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.inbuild.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.inbuild.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inbuild.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inbuild.ai/terms
created: '2026-12-17'
description: inBuild provides AI-powered invoice processing tailored for the construction industry, integrating seamlessly with Procore and Outlook to automate document handling, cost assignment, and syncing. The platform leverages machine learning to extract data from invoices, classify line items, and reduce manual entry, aiming to improve efficiency and accuracy for construction firms. Founded as a Y Combinator-backed startup, inBuild focuses on streamlining financial workflows in construction projects.
image: https://cdn.prod.website-files.com/668c66d3ec599e9ae8279e2c/6aa888a26c7d4219b070fc41_website_graphurl_previews.jpg
layout: provider
modified: '2026-12-17'
name: inBuild
nav: Providers
network: true
overview: 'inBuild is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Construction, Invoice Processing, and Automation.


  inBuild''s developer surface includes getting-started guide, documentation, API reference, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: inBuild Plans Pricing
  plan_count: 10
  slug: inbuild-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 15.1
      score: 15.1
      weight: 0.15
    base: 23.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 24.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: inBuild Domain Security
  slug: inbuild-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inbuild
tags:
- Company
- Artificial Intelligence
- Construction
- Invoice Processing
- Automation
website: https://www.inbuild.ai/
---
