---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: RedirectBoss Agentic Access
  operation_count: 18
  slug: redirectboss-com-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.redirectboss.com
  baseurl_source: declared
  description: The Analytics API from RedirectBoss — 5 operation(s) for analytics.
  name: RedirectBoss Analytics API
  slug: redirectboss-com-analytics-api
- baseURL: https://api.redirectboss.com
  baseurl_source: declared
  description: The Hosts API from RedirectBoss — 5 operation(s) for hosts.
  name: RedirectBoss Hosts API
  slug: redirectboss-com-hosts-api
- baseURL: https://api.redirectboss.com
  baseurl_source: declared
  description: The Redirects API from RedirectBoss — 2 operation(s) for redirects.
  name: RedirectBoss Redirects API
  slug: redirectboss-com-redirects-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/redirectboss-com/capabilities/redirectboss-com-capability-edges.yml
  title: RedirectBoss Business Capability Map
  type: CapabilityMap
  url: capabilities/redirectboss-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/redirectboss-com/agentic-access/redirectboss-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/redirectboss-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/redirectboss-com/plans/redirectboss-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redirectboss-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/redirectboss-com/rules/redirectboss-com-rules.yml
  title: ''
  type: Spectral
  url: rules/redirectboss-com-rules.yml
- group: design
  href: https://artifacts.apis.io/redirectboss-com/vocabulary/redirectboss-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/redirectboss-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/redirectboss-com/errors/redirectboss-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/redirectboss-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/redirectboss-com/conformance/redirectboss-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redirectboss-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/redirectboss-com/hosts/redirectboss-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redirectboss-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/redirectboss-com/vendors/redirectboss-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/redirectboss-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/redirectboss-com/authentication/redirectboss-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redirectboss-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/redirectboss-com/security/redirectboss-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redirectboss-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.redirectboss.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.redirectboss.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.redirectboss.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redirectboss.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.redirectboss.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.redirectboss.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redirectboss.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redirectboss.com/privacy
created: '2026-11-22'
description: RedirectBoss provides professional domain redirect management services, offering a simple dashboard and API to create, bulk import, and automate 301/302 redirects across multiple domains. Designed for support teams and developers, it includes role‑based access, audit logs, and an MCP server for AI‑driven automation. The platform supports one‑CNAME setup, bulk import via API, and detailed analytics, aiming to streamline URL migration and traffic management without complexity.
image: https://www.redirectboss.com/rb-logo-light.png
layout: provider
modified: '2026-11-22'
name: RedirectBoss
nav: Providers
network: true
overview: 'RedirectBoss publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Analytics API, Hosts API, and Redirects API. Tagged areas include Redirects, Domain Management, MCP, and Software-as-a-Service.


  The RedirectBoss catalog on APIs.io includes 1 Spectral governance ruleset.


  RedirectBoss'' developer surface includes authentication, documentation, API reference, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: RedirectBoss Plans Pricing
  plan_count: 5
  slug: redirectboss-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: RedirectBoss API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 1
  slug: redirectboss-com-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.53
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 55.7
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RedirectBoss Authentication
  slug: redirectboss-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RedirectBoss Domain Security
  slug: redirectboss-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: redirectboss-com
tags:
- Redirects
- Domain Management
- MCP
- Software-as-a-Service
website: https://www.redirectboss.com/
---
