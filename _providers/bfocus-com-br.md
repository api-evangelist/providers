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
  band: agent-ready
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
    idempotency: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.bfocus.com.br
  baseurl_source: declared
  description: API pública do bFocus providing lead management and customer support.
  name: bFocus API
  slug: bfocus-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/bfocus-com-br/plans/bfocus-com-br-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bfocus-com-br-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bfocus-com-br/conventions/bfocus-com-br-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bfocus-com-br-conventions.yml
- group: design
  href: https://artifacts.apis.io/bfocus-com-br/conventions/bfocus-com-br-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bfocus-com-br-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bfocus-com-br/authentication/bfocus-com-br-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bfocus-com-br-authentication.yml
- group: design
  href: https://artifacts.apis.io/bfocus-com-br/conformance/bfocus-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bfocus-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bfocus-com-br/llms/bfocus-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bfocus-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/bfocus-com-br/well-known/bfocus-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bfocus-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/bfocus-com-br/hosts/bfocus-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bfocus-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/bfocus-com-br/vendors/bfocus-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bfocus-com-br-vendors.yml
- group: build
  href: https://artifacts.apis.io/bfocus-com-br/packages/bfocus-com-br-packages.yml
  title: ''
  type: SDKs
  url: packages/bfocus-com-br-packages.yml
- group: build
  href: https://artifacts.apis.io/bfocus-com-br/packages/bfocus-com-br-packages.yml
  title: ''
  type: Packages
  url: packages/bfocus-com-br-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bfocus.com.br/en/desenvolvedores
- group: auth
  href: https://artifacts.apis.io/bfocus-com-br/security/bfocus-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bfocus-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bfocus.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bfocus.com.br/desenvolvedores
- group: docs
  title: ''
  type: APIReference
  url: https://api.bfocus.com.br/api/v1/integration/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bfocus.com.br/precos
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bfocus.com.br/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bfocus.com.br/privacidade
- group: operate
  title: ''
  type: Support
  url: https://www.bfocus.com.br/atendimento
- group: commercial
  href: https://artifacts.apis.io/bfocus-com-br/terms/bfocus-com-br-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bfocus-com-br-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bfocus-com-br/privacy/bfocus-com-br-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bfocus-com-br-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bfocus-com-br/eligibility/bfocus-com-br-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bfocus-com-br-eligibility.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://api.bfocus.com.br/mcp
  - status: 200
    url: https://bfocus.com.br/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: bFocus provides AI‑enhanced lead management and customer support platform for businesses. It offers chat, ticketing, SLA management, project tracking, error monitoring, and integrates with WhatsApp, email, GitHub, and other services. The solution includes SDKs in multiple languages, widgets for native apps, and compliance with LGPD. The platform targets small to medium enterprises seeking automated customer interaction and workflow automation.
image: https://www.bfocus.com.br/social/og-image.png
layout: provider
modified: '2026-11-02'
name: bFocus
nav: Providers
network: true
overview: 'bFocus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Lead Management, Customer Service, Software-as-a-Service, and Brazil.


  bFocus'' developer surface includes authentication, getting-started guide, documentation, API reference, pricing, support, and 17 more developer resources.'
plans:
- name: bFocus Plans Pricing
  plan_count: 20
  slug: bfocus-com-br-plans-pricing
random_paper: 23
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 41.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.94
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 44.6
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: bFocus Authentication
  slug: bfocus-com-br-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: bFocus Domain Security
  slug: bfocus-com-br-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bfocus-com-br
tags:
- Artificial Intelligence
- Lead Management
- Customer Service
- Software-as-a-Service
- Brazil
website: https://bfocus.com.br/
---
