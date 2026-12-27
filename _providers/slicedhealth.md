---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agentic_commerce: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/slicedhealth/llms/slicedhealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slicedhealth-llms.txt
- group: agent
  href: https://artifacts.apis.io/slicedhealth/well-known/slicedhealth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slicedhealth-well-known.yml
- group: other
  href: https://artifacts.apis.io/slicedhealth/hosts/slicedhealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/slicedhealth-hosts.yml
- group: build
  href: https://artifacts.apis.io/slicedhealth/integrations/slicedhealth-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/slicedhealth-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/slicedhealth/vendors/slicedhealth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/slicedhealth-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.slicedhealth.com/
- group: auth
  href: https://artifacts.apis.io/slicedhealth/security/slicedhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slicedhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slicedhealth.com
- group: company
  title: ''
  type: About
  url: https://slicedhealth.com/about/
- group: other
  title: ''
  type: Leadership
  url: https://slicedhealth.com/our-team/
- group: commercial
  title: ''
  type: Pricing
  url: https://slicedhealth.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://slicedhealth.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://slicedhealth.com/contact/
- group: start
  title: ''
  type: Login
  url: https://diced.slicedhealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slicedhealth.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slicedhealth.com/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/slicedhealth/
- group: other
  title: ''
  type: X
  url: https://x.com/SlicedHealth
created: '2026-12-23'
description: SlicedHealth is a healthcare revenue intelligence company that brings clarity to payer contracts and control to financial performance for health systems, hospitals, specialty practices and ambulatory surgery centers. Its platform models payer contract terms to deliver contract and variance analysis, underpayment and denial identification, business intelligence, claim estimation and price transparency, plus the SlicedIQ and Grow offerings for revenue operations. Backed by Arthur Ventures. No public developer API or API documentation is published on its site; the customer application is a login-gated web app.
image: https://slicedhealth.com/wp-content/uploads/2025/07/SlicedHealth-logo-w-Reg-updated-green-Web.png
layout: provider
modified: '2026-12-23'
name: SlicedHealth
nav: Providers
network: true
overview: 'SlicedHealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Revenue Cycle Management, Payer Contracts, and Price Transparency.


  SlicedHealth''s developer surface includes documentation, pricing, engineering blog, support, and 14 more developer resources.'
plans:
- name: SlicedHealth Plans Pricing
  plan_count: 0
  slug: slicedhealth-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 16.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.09
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SlicedHealth Domain Security
  slug: slicedhealth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: slicedhealth
tags:
- Company
- Healthcare
- Revenue Cycle Management
- Payer Contracts
- Price Transparency
- Business Intelligence
- Hospitals
website: https://slicedhealth.com
---
