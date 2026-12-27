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
- group: design
  href: https://artifacts.apis.io/dimely/conformance/dimely-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dimely-conformance.yml
- group: other
  href: https://artifacts.apis.io/dimely/hosts/dimely-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dimely-hosts.yml
- group: build
  href: https://artifacts.apis.io/dimely/integrations/dimely-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dimely-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dimely/vendors/dimely-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dimely-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dimely/security/dimely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dimely-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dimely.com/
- group: company
  title: ''
  type: Blog
  url: https://dimely.com/blog
- group: start
  title: ''
  type: Login
  url: https://dashboard.dimely.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dimely.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dimely.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usedimely
- group: other
  title: ''
  type: X
  url: https://x.com/UseDimely
created: '2026-12-15'
description: Dimely (legal entity Kalo Technologies, Inc., San Francisco, founded 2022, backed by Y Combinator) builds contract-to-cash automation for B2B SaaS finance teams. Its AI billing operations layer reads signed contracts and order forms, applies billing logic, validates billing and revenue terms (including ASC 606 revenue recognition) against the CRM and operational systems, and syncs clean data into ERPs and billing systems such as NetSuite, Stripe and Maxio, with integrations for Salesforce, HubSpot, QuickBooks, Sage Intacct, Xero, Zuora, Recurly, Snowflake and others. No public developer API or API documentation was found on its site.
image: https://dimely.com/og-default.jpg
layout: provider
modified: '2026-12-15'
name: Dimely
nav: Providers
network: true
overview: 'Dimely is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Billing, Revenue Automation, Revenue Recognition, and Finance Operations.


  Dimely''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Dimely Plans Pricing
  plan_count: 0
  slug: dimely-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Dimely Rate Limits
  slug: dimely-rate-limits
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 15.1
      score: 13.8
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.5
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dimely Domain Security
  slug: dimely-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dimely
tags:
- Company
- Billing
- Revenue Automation
- Revenue Recognition
- Finance Operations
- Contract Management
- Software-as-a-Service
- Artificial Intelligence
website: https://dimely.com/
---
