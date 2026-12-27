---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/blixo/plans/blixo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blixo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/blixo/hosts/blixo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blixo-hosts.yml
- group: other
  href: https://artifacts.apis.io/blixo/vendors/blixo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blixo-vendors.yml
- group: build
  href: https://artifacts.apis.io/blixo/packages/blixo-packages.yml
  title: ''
  type: SDKs
  url: packages/blixo-packages.yml
- group: build
  href: https://artifacts.apis.io/blixo/packages/blixo-packages.yml
  title: ''
  type: Packages
  url: packages/blixo-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blixo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blixo.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://blixo.com/pricing
- group: start
  title: ''
  type: Login
  url: https://blixo.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://blixo.com/docs
- group: company
  title: ''
  type: Blog
  url: https://blixo.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Blixo
- group: auth
  href: https://artifacts.apis.io/blixo/security/blixo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blixo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blixo.com
coverage:
  checked: '2026-12-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite accessible documentation.
  evidence:
  - status: 404
    url: https://api.blixo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Blixo is an all-in-one replacement for invoicing, subscription management, collections, and cash application software. It offers AI-driven accounts receivable automation, subscription billing, automated collections, and cash application features, helping businesses streamline invoice-to-cash processes, improve cash flow, and reduce manual effort. The platform provides customizable invoicing, dunning management, revenue recognition, and integration with banks and ERP systems, delivering a comprehensive financial operations solution for SaaS and subscription-based companies.
image: https://blixo-images.s3.us-west-2.amazonaws.com/landing/blixo-accounts-receivable-automation.png
layout: provider
modified: '2026-12-10'
name: Blixo
nav: Providers
network: true
overview: 'Blixo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Billing, Automation, and Software-as-a-Service.


  Blixo''s developer surface includes pricing, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Blixo Plans Pricing
  plan_count: 2
  slug: blixo-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.98
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 19.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blixo Domain Security
  slug: blixo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blixo
tags:
- Company
- Fintech
- Billing
- Automation
- Software-as-a-Service
website: https://blixo.com
---
