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
- acting_count: 3
  human_in_the_loop: 0
  name: Odoo Agentic Access
  operation_count: 3
  slug: odoo-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- description: Odoo's external API for integrating with the platform using JSON-RPC and XML-RPC protocols for accessing all business modules.
  name: Odoo External API
  slug: odoo-external-api
- baseURL_template: https://{instance}.odoo.com
  baseurl_source: spec_template
  description: Unauthenticated XML-RPC endpoint for version + authentication
  name: Odoo Common API
  phrasing_intents:
  - id: postXmlrpc2Common
    intent: Get server metadata or authenticate
    question: What version of the database server is running?
  phrasing_ops: 1
  slug: odoo-common-api
- baseURL_template: https://{instance}.odoo.com
  baseurl_source: spec_template
  description: JSON-RPC transport for the same operations
  name: Odoo JSON-RPC API
  phrasing_intents:
  - id: postJsonrpc
    intent: Call an Odoo service method over JSON-RPC
    question: How do I call an object or common service method over JSON-RPC?
  phrasing_ops: 1
  slug: odoo-json-rpc-api
- baseURL_template: https://{instance}.odoo.com
  baseurl_source: spec_template
  description: Authenticated XML-RPC endpoint for model operations
  name: Odoo Object API
  phrasing_intents:
  - id: postXmlrpc2Object
    intent: Call a method on an Odoo model
    question: How do I create a new customer record through the XML-RPC object endpoint?
  phrasing_ops: 1
  slug: odoo-object-api
artifact_total: 16
collections:
- collection_type: open
  name: Odoo External Common API
  slug: open-odoo-common-api
- collection_type: open
  name: Odoo External Common JSON-RPC API
  slug: open-odoo-json-rpc-api
- collection_type: open
  name: Odoo External Common Object API
  slug: open-odoo-object-api
- collection_type: open
  name: Odoo External API
  slug: open-odoo
common:
- group: commercial
  href: https://artifacts.apis.io/odoo/plans/odoo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/odoo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/odoo/rate-limits/odoo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/odoo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/odoo/finops/odoo-finops.yml
  title: ''
  type: FinOps
  url: finops/odoo-finops.yml
- group: agent
  href: https://artifacts.apis.io/odoo/agentic-access/odoo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/odoo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/odoo/security/odoo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/odoo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/odoo/security/odoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odoo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/odoo/authentication/odoo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/odoo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/odoo
- group: company
  title: ''
  type: Website
  url: https://www.odoo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.odoo.com/documentation/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/odoo
- group: build
  title: ''
  type: Integrations
  url: https://apps.odoo.com/apps
- group: company
  title: ''
  type: Blog
  url: https://www.odoo.com/blog
created: '2026-03-16'
description: Odoo is an open-source suite of business applications covering ERP, CRM, eCommerce, accounting, inventory, and more. Odoo provides external APIs for integrating with the Odoo platform using JSON-RPC and XML-RPC protocols.
finops:
- has_sources: false
  method: generated
  name: Odoo Finops
  primary_unit: request
  service_category: API
  slug: odoo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/odoo.png
layout: provider
modified: '2026-04-28'
name: Odoo
nav: Providers
network: true
overview: 'Odoo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Common API, JSON-RPC API, Object API, and 1 more. Tagged areas include Business Applications, CRM, ERP, Open Source, and Accounting.


  The Odoo catalog on APIs.io includes 1 Spectral governance ruleset.


  Odoo''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Odoo Plans Pricing
  plan_count: 3
  slug: odoo-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Odoo Rate Limits
  slug: odoo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Odoo API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: odoo-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.58
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/odoo/odoo-2026-06-20T190621.png
security:
- kind: authentication
  name: Odoo Authentication
  slug: odoo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Odoo Domain Security
  slug: odoo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Odoo Vulnerability Disclosure
  slug: odoo-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: odoo
tags:
- Business Applications
- CRM
- ERP
- Open Source
- Accounting
website: https://www.odoo.com/
---
