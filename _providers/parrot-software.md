---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Parrot Software Agentic Access
  operation_count: 14
  slug: parrot-software-agentic-access
  summary_line: 14 operations
api_count: 15
apis:
- baseURL: https://api.parrot.rest/external
  baseurl_source: declared
  description: The Endpoints API from Parrot Software, for endpoints.
  name: Parrot Software Endpoints API
  slug: parrot-software-endpoints-api
- baseURL: https://api.parrot.rest/external
  baseurl_source: declared
  description: The Endpoints/Discounts API from Parrot Software, for endpoints/discounts.
  name: Parrot Software Endpoints/Discounts API
  slug: parrot-software-endpoints-discounts-api
- baseURL: https://api.parrot.rest/external
  baseurl_source: declared
  description: The Endpoints/Inventory Management API from Parrot Software, for endpoints/inventory management.
  name: Parrot Software Endpoints/Inventory Management API
  slug: parrot-software-endpoints-inventory-management-api
- baseURL: https://api.parrot.rest/external
  baseurl_source: declared
  description: The Endpoints/Orders API from Parrot Software, for endpoints/orders.
  name: Parrot Software Endpoints/Orders API
  slug: parrot-software-endpoints-orders-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/parrot-software/agentic-access/parrot-software-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parrot-software-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/parrot-software/rate-limits/parrot-software-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parrot-software-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parrot-software/plans/parrot-software-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parrot-software-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/parrot-software/rules/parrot-software-rules.yml
  title: ''
  type: Spectral
  url: rules/parrot-software-rules.yml
- group: design
  href: https://artifacts.apis.io/parrot-software/vocabulary/parrot-software-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parrot-software-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/parrot-software/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/parrot-software/changelog/parrot-software-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/parrot-software-changelog.yml
- group: design
  href: https://artifacts.apis.io/parrot-software/conventions/parrot-software-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parrot-software-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.parrotsoftware.io/doc-831625
- group: design
  href: https://artifacts.apis.io/parrot-software/lifecycle/parrot-software-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parrot-software-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parrot-software/errors/parrot-software-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parrot-software-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parrot-software/conformance/parrot-software-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parrot-software-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parrot-software/llms/parrot-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parrot-software-llms.txt
- group: other
  href: https://artifacts.apis.io/parrot-software/hosts/parrot-software-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/parrot-software-hosts.yml
- group: build
  href: https://artifacts.apis.io/parrot-software/integrations/parrot-software-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/parrot-software-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/parrot-software/vendors/parrot-software-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/parrot-software-vendors.yml
- group: auth
  href: https://artifacts.apis.io/parrot-software/authentication/parrot-software-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parrot-software-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://parrotsoftware.io/
- group: auth
  href: https://artifacts.apis.io/parrot-software/security/parrot-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parrot-software-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.parrotsoftware.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.parrotsoftware.io/doc-516729
- group: company
  title: ''
  type: Blog
  url: https://parrotsoftware.com.mx/blog
- group: start
  title: ''
  type: Login
  url: https://admin.parrot.rest/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parrotsoftware.com.mx/aviso-privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parrotsoftware.com.mx/terminos-y-condiciones-de-uso-de-software-y-presentacion-de-servicios
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://parrotsoftware.com.mx/aviso-privacidad
- group: commercial
  title: ''
  type: Pricing
  url: https://parrotsoftware.com.mx/plan-early
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parrot-software
created: '2026-12-23'
description: Parrot (Parrot Software) is a Mexico-based, Y Combinator-backed restaurant point-of-sale (POS) platform for cafes, taquerias, quick-service and casual restaurants and chains, combining POS, inventory, delivery-app channel management (Rappi, Uber Eats, DiDi Food), payments (Parrot Pay), QR self-invoicing (CFDI facturación) and growth tools (Parrot Grow). Its Parrot External API is a read-only, Bearer private-key REST API at api.parrot.rest/external for reporting on stores, orders, order items, payments, invoices, discounts, cashier sessions, store users and inventory supplies, suppliers and supply events.
layout: provider
modified: '2026-12-23'
name: Parrot Software
nav: Providers
network: true
overview: 'Parrot Software publishes 15 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Endpoints API, Endpoints/Discounts API, Endpoints/Inventory Management API, and 1 more. Tagged areas include Company, Point-of-Sale, Restaurant, Hospitality, and Inventory.


  The Parrot Software catalog on APIs.io includes 1 Spectral governance ruleset.


  Parrot Software''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Parrot Software Plans Pricing
  plan_count: 1
  slug: parrot-software-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Parrot Software Rate Limits
  slug: parrot-software-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Parrot Software API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 1
  slug: parrot-software-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    base: 46.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.82
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.8
    catalog_earned_first_party: 16.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 52.0
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Parrot Software Authentication
  slug: parrot-software-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Parrot Software Domain Security
  slug: parrot-software-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 3
skills:
- name: parrot-software-daily-sales-report
  slug: parrot-software-daily-sales-report
  url: https://artifacts.apis.io/parrot-software/skills/parrot-software-daily-sales-report.md
- name: parrot-software-discount-audit
  slug: parrot-software-discount-audit
  url: https://artifacts.apis.io/parrot-software/skills/parrot-software-discount-audit.md
- name: parrot-software-inventory-snapshot
  slug: parrot-software-inventory-snapshot
  url: https://artifacts.apis.io/parrot-software/skills/parrot-software-inventory-snapshot.md
slug: parrot-software
tags:
- Company
- Point-of-Sale
- Restaurant
- Hospitality
- Inventory
- Payments
- Mexico
- Order
website: https://parrotsoftware.io/
---
