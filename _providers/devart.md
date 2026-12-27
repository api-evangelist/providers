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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer API for Devart services as described in the documentation.
  name: Devart API
  slug: devart-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/devart/llms/devart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devart-llms.txt
- group: agent
  href: https://artifacts.apis.io/devart/well-known/devart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/devart-well-known.yml
- group: other
  href: https://artifacts.apis.io/devart/hosts/devart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/devart-hosts.yml
- group: other
  href: https://artifacts.apis.io/devart/vendors/devart-vendors.yml
  title: ''
  type: Vendors
  url: vendors/devart-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.devart.com/using-website/terms-of-use.html
- group: operate
  title: ''
  type: Support
  url: https://support.devart.com/portal/en/community
- group: operate
  title: ''
  type: StatusPage
  url: https://status.devart.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.devart.com/using-website/privacy-policy.html
- group: company
  title: ''
  type: Blog
  url: https://blog.devart.com/
- group: auth
  href: https://artifacts.apis.io/devart/security/devart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.devart.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.devart.com/
- group: commercial
  href: https://artifacts.apis.io/devart/terms/devart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/devart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/devart/eligibility/devart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/devart-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/devart/data-license/devart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/devart-data-license.yml
coverage:
  checked: '2026-10-20'
  detail: Docs site returns a JavaScript shell, preventing machine‑readable extraction of an OpenAPI spec.
  evidence:
  - status: 200
    url: https://devart.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-20'
description: Devart provides a comprehensive suite of database management software and developer tools, including data connectivity solutions, IDE extensions, and productivity utilities. Their products span SQL Server, MySQL, Oracle, PostgreSQL, and cloud services, helping enterprises streamline complex data tasks, improve workflow efficiency, and ensure reliable data integration across diverse environments.
image: https://cdn0.devart.com/images/og/devart-1200-630.png
layout: provider
modified: '2026-10-20'
name: Devart
nav: Providers
network: true
overview: 'Devart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Database, Developer Tools, Data Connectivity, and Software.


  Devart''s developer surface includes support, engineering blog, documentation, and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 16.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.99
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 17.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/devart/devart-2026-11-03T130600.png
security:
- kind: domain-security
  name: Devart Domain Security
  slug: devart-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: devart
tags:
- Company
- Database
- Developer Tools
- Data Connectivity
- Software
website: https://www.devart.com/
---
