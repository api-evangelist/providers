---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: HostBill Agentic Access
  operation_count: 8
  slug: hostbill-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 8
apis:
- baseURL: https://yourinstance.hostbillapp.com/api2.php
  baseurl_source: declared
  description: The Accounts API from HostBill — 1 operation(s) for accounts.
  name: HostBill Accounts API
  slug: hostbill-accounts-api
- baseURL: https://yourinstance.hostbillapp.com/api2.php
  baseurl_source: declared
  description: The Admin API from HostBill — 1 operation(s) for admin.
  name: HostBill Admin API
  slug: hostbill-admin-api
- baseURL: https://yourinstance.hostbillapp.com/api2.php
  baseurl_source: declared
  description: The Clients API from HostBill — 1 operation(s) for clients.
  name: HostBill Clients API
  slug: hostbill-clients-api
- baseURL: https://yourinstance.hostbillapp.com/api2.php
  baseurl_source: declared
  description: The Domains API from HostBill — 1 operation(s) for domains.
  name: HostBill Domains API
  slug: hostbill-domains-api
- baseURL: https://yourinstance.hostbillapp.com/api2.php
  baseurl_source: declared
  description: The Invoices API from HostBill — 1 operation(s) for invoices.
  name: HostBill Invoices API
  slug: hostbill-invoices-api
- baseURL: https://yourinstance.hostbillapp.com/api2.php
  baseurl_source: declared
  description: The Orders API from HostBill — 1 operation(s) for orders.
  name: HostBill Orders API
  slug: hostbill-orders-api
- baseURL: https://yourinstance.hostbillapp.com/api2.php
  baseurl_source: declared
  description: The Tickets API from HostBill — 1 operation(s) for tickets.
  name: HostBill Tickets API
  slug: hostbill-tickets-api
- baseURL: https://yourinstance.hostbillapp.com/api2.php
  baseurl_source: declared
  description: The Transactions API from HostBill — 1 operation(s) for transactions.
  name: HostBill Transactions API
  slug: hostbill-transactions-api
artifact_total: 25
collections:
- collection_type: open
  name: HostBill Admin Accounts API
  slug: open-hostbill-accounts-api
- collection_type: open
  name: HostBill Accounts Admin API
  slug: open-hostbill-admin-api
- collection_type: open
  name: HostBill Admin Accounts Clients API
  slug: open-hostbill-clients-api
- collection_type: open
  name: HostBill Admin Accounts Domains API
  slug: open-hostbill-domains-api
- collection_type: open
  name: HostBill Admin Accounts Invoices API
  slug: open-hostbill-invoices-api
- collection_type: open
  name: HostBill Admin Accounts Orders API
  slug: open-hostbill-orders-api
- collection_type: open
  name: HostBill Admin Accounts Tickets API
  slug: open-hostbill-tickets-api
- collection_type: open
  name: HostBill Admin Accounts Transactions API
  slug: open-hostbill-transactions-api
- collection_type: open
  name: HostBill Admin API
  slug: open-hostbill
common:
- group: commercial
  href: https://artifacts.apis.io/hostbill/plans/hostbill-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hostbill-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hostbill/rate-limits/hostbill-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hostbill-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hostbill/finops/hostbill-finops.yml
  title: ''
  type: FinOps
  url: finops/hostbill-finops.yml
- group: other
  href: https://artifacts.apis.io/hostbill/capabilities/hostbill-capability-edges.yml
  title: HostBill Business Capability Map
  type: CapabilityMap
  url: capabilities/hostbill-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hostbill/agentic-access/hostbill-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hostbill-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hostbill/security/hostbill-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hostbill-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hostbill/security/hostbill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hostbill-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hostbill/authentication/hostbill-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hostbill-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hostbill
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hostbill
- group: company
  title: ''
  type: Website
  url: https://hostbillapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hostbillapp.com/features/
- group: operate
  title: ''
  type: Support
  url: https://hostbillapp.com/support/
- group: company
  title: ''
  type: Blog
  url: https://blog.hostbillapp.com/feed/
created: '2025-02-09'
description: HostBill is a comprehensive billing and automation software for web hosting providers, domain registrars, and online service companies. HostBill provides an Admin API that enables custom applications to call HostBill functions remotely via HTTP protocol or from HostBill modules.
finops:
- has_sources: false
  method: generated
  name: HostBill Finops
  primary_unit: request
  service_category: API
  slug: hostbill-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hostbill.png
layout: provider
modified: '2026-05-19'
name: HostBill
nav: Providers
network: true
overview: 'HostBill is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Accounts API, Admin API, Clients API, and 5 more. Tagged areas include Automation, Billing, Domain Registration, and Web Hosting.


  The HostBill catalog on APIs.io includes 1 Spectral governance ruleset.


  HostBill''s developer surface includes authentication, documentation, support, engineering blog, and 10 more developer resources.'
plans:
- name: HostBill Plans Pricing
  plan_count: 3
  slug: hostbill-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: HostBill Rate Limits
  slug: hostbill-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: HostBill API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: hostbill-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.55
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 49.8
    developer_ergonomics: 27.9
    discoverability: 69.6
    operational_transparency: 21.4
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hostbill/hostbill-2026-06-20T182839.png
security:
- kind: authentication
  name: HostBill Authentication
  slug: hostbill-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: HostBill Domain Security
  slug: hostbill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HostBill Vulnerability Disclosure
  slug: hostbill-vulnerability-disclosure
  summary_line: no policy recorded
slug: hostbill
tags:
- Automation
- Billing
- Domain Registration
- Web Hosting
website: https://hostbillapp.com/
---
