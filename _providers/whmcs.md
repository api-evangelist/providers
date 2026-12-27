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
    operation_distinctiveness: distinct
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: WHMCS Agentic Access
  operation_count: 19
  slug: whmcs-agentic-access
  summary_line: 19 operations · 10 acting
api_count: 1
apis:
- baseURL: https://{your-domain}/includes/api.php
  baseurl_source: declared
  description: OAuth and SSO authentication operations
  name: WHMCS Authentication API
  slug: whmcs-authentication-api
- baseURL: https://{your-domain}/includes/api.php
  baseurl_source: declared
  description: Invoice, payment, and transaction management
  name: WHMCS Billing API
  slug: whmcs-billing-api
- baseURL: https://{your-domain}/includes/api.php
  baseurl_source: declared
  description: Client account management operations
  name: WHMCS Clients API
  slug: whmcs-clients-api
- baseURL: https://{your-domain}/includes/api.php
  baseurl_source: declared
  description: Domain registration and management
  name: WHMCS Domains API
  slug: whmcs-domains-api
- baseURL: https://{your-domain}/includes/api.php
  baseurl_source: declared
  description: Order and quote management operations
  name: WHMCS Orders API
  slug: whmcs-orders-api
- baseURL: https://{your-domain}/includes/api.php
  baseurl_source: declared
  description: Ticket and announcement management
  name: WHMCS Support API
  slug: whmcs-support-api
- baseURL: https://{your-domain}/includes/api.php
  baseurl_source: declared
  description: System administration and configuration
  name: WHMCS System API
  slug: whmcs-system-api
artifact_total: 33
collections:
- collection_type: open
  name: WHMCS Authentication API
  slug: open-whmcs-authentication-api
- collection_type: open
  name: WHMCS Authentication Billing API
  slug: open-whmcs-billing-api
- collection_type: open
  name: WHMCS Authentication Clients API
  slug: open-whmcs-clients-api
- collection_type: open
  name: WHMCS Authentication Domains API
  slug: open-whmcs-domains-api
- collection_type: open
  name: WHMCS Authentication Orders API
  slug: open-whmcs-orders-api
- collection_type: open
  name: WHMCS Authentication Support API
  slug: open-whmcs-support-api
- collection_type: open
  name: WHMCS Authentication System API
  slug: open-whmcs-system-api
- collection_type: open
  name: WHMCS API
  slug: open-whmcs
common:
- group: commercial
  href: https://artifacts.apis.io/whmcs/plans/whmcs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whmcs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whmcs/rate-limits/whmcs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whmcs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whmcs/finops/whmcs-finops.yml
  title: ''
  type: FinOps
  url: finops/whmcs-finops.yml
- group: other
  href: https://artifacts.apis.io/whmcs/capabilities/whmcs-capability-edges.yml
  title: WHMCS Business Capability Map
  type: CapabilityMap
  url: capabilities/whmcs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/whmcs/agentic-access/whmcs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whmcs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/whmcs/security/whmcs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/whmcs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/whmcs/security/whmcs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whmcs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/whmcs/authentication/whmcs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whmcs-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whmcs-ltd
- group: company
  title: ''
  type: Website
  url: https://www.whmcs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.whmcs.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.whmcs.com/api-reference/
- group: company
  title: ''
  type: Blog
  url: https://blog.whmcs.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WHMCS
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.whmcs.com/
- group: operate
  title: ''
  type: Forums
  url: https://whmcs.community/
- group: operate
  title: ''
  type: StatusPage
  url: https://whmcsstatus.com/
created: '2025-02-09'
description: WHMCS (Web Host Manager Complete Solution) is a leading web hosting automation platform that provides billing, client management, support, domain management, and provisioning automation for web hosting businesses. It offers a comprehensive API with 150+ commands covering clients, orders, invoicing, domains, support tickets, and system administration.
examples:
- key_count: 4
  name: WHMCS Create Invoice Example
  slug: whmcs-create-invoice-example
- key_count: 4
  name: WHMCS Get Clients Example
  slug: whmcs-get-clients-example
- key_count: 4
  name: WHMCS Open Ticket Example
  slug: whmcs-open-ticket-example
- key_count: 4
  name: WHMCS Validate Login Example
  slug: whmcs-validate-login-example
finops:
- has_sources: false
  method: generated
  name: WHMCS Finops
  primary_unit: request
  service_category: API
  slug: whmcs-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whmcs.png
json_schemas:
- name: WHMCS Client
  property_count: 19
  slug: whmcs-client
- name: WHMCS Invoice
  property_count: 15
  slug: whmcs-invoice
- name: WHMCS Support Ticket
  property_count: 16
  slug: whmcs-ticket
json_structures:
- name: WHMCS Api Structure
  property_count: 0
  slug: whmcs-api-structure
jsonld:
- class_count: 12
  name: Whmcs Context
  property_count: 23
  slug: whmcs-context
layout: provider
modified: '2026-05-19'
name: WHMCS
nav: Providers
network: true
overview: 'WHMCS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authentication API, Billing API, Clients API, and 4 more. Tagged areas include Web Hosting, Billing Automation, Client Management, Domain Management, and Support Tickets.


  The WHMCS catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  WHMCS''s developer surface includes authentication, documentation, API reference, engineering blog, and 13 more developer resources.'
plans:
- name: WHMCS Plans Pricing
  plan_count: 3
  slug: whmcs-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: WHMCS Rate Limits
  slug: whmcs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WHMCS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: whmcs-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: WHMCS API Rules
  rule_count: 10
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 5
  slug: whmcs-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.48
  coverage:
    artifact_dirs: 24
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 62.3
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 40.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/whmcs/whmcs-2026-06-20T201446.png
security:
- kind: authentication
  name: WHMCS Authentication
  slug: whmcs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: WHMCS Domain Security
  slug: whmcs-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: WHMCS Vulnerability Disclosure
  slug: whmcs-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: whmcs
tags:
- Web Hosting
- Billing Automation
- Client Management
- Domain Management
- Support Tickets
- Provisioning
website: https://www.whmcs.com/
---
