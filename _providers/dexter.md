---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/dexter/rate-limits/dexter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dexter-rate-limits.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.getdexter.co/vulnerability_disclosure_policy/
- group: agent
  href: https://artifacts.apis.io/dexter/llms/dexter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dexter-llms.txt
- group: auth
  href: https://artifacts.apis.io/dexter/well-known/dexter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dexter-security.txt
- group: auth
  href: https://artifacts.apis.io/dexter/well-known/dexter-getdexter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dexter-getdexter-security.txt
- group: agent
  href: https://artifacts.apis.io/dexter/well-known/dexter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dexter-well-known.yml
- group: other
  href: https://artifacts.apis.io/dexter/hosts/dexter-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dexter-hosts.yml
- group: build
  href: https://artifacts.apis.io/dexter/integrations/dexter-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dexter-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dexter/vendors/dexter-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dexter-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getdexter
- group: company
  title: ''
  type: Website
  url: https://www.getdexter.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getdexter.co/
- group: company
  title: ''
  type: Blog
  url: https://engineering.getdexter.co/
- group: start
  title: ''
  type: Login
  url: https://app.getdexter.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.getdexter.co/framework_and_service_agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getdexter.co/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getdexter/
- group: auth
  href: https://artifacts.apis.io/dexter/security/dexter-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dexter-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dexter/security/dexter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dexter-domain-security.yml
created: '2026-12-15'
description: 'Dexter (Dexter Technologies GmbH, Berlin; backed by Y Combinator) offers spend intelligence for complex enterprises: it reads supplier invoices and uses AI to categorize every line item. This gives procurement and finance teams item-level spend visibility across all their ERPs, without an ERP integration project. Teams can track item prices over time, find off-contract spend and leakage, and identify savings. Customers use Dexter through its web application at app.getdexter.co. Its public documentation covers the service agreement, vulnerability disclosure and integrations.'
image: https://www.getdexter.co/images/social-sharing-new.png
layout: provider
modified: '2026-12-15'
name: Dexter
nav: Providers
network: true
overview: 'Dexter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spend Intelligence, Procurement, Invoice Processing, and Artificial Intelligence.


  Dexter''s developer surface includes documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Dexter Plans Pricing
  plan_count: 0
  slug: dexter-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Dexter Rate Limits
  slug: dexter-rate-limits
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    base: 18.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.28
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.9
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dexter Domain Security
  slug: dexter-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dexter Vulnerability Disclosure
  slug: dexter-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dexter
tags:
- Company
- Spend Intelligence
- Procurement
- Invoice Processing
- Artificial Intelligence
- Spend Analytics
- Enterprise
website: https://www.getdexter.co/
---
