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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Axonaut provides a French‑language SaaS for business management, covering CRM, invoicing, accounting, HR and more.
  name: Axonaut API
  slug: axonaut-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/axonaut/llms/axonaut-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axonaut-llms.txt
- group: auth
  href: https://artifacts.apis.io/axonaut/well-known/axonaut-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/axonaut-support-security.txt
- group: agent
  href: https://artifacts.apis.io/axonaut/well-known/axonaut-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/axonaut-well-known.yml
- group: other
  href: https://artifacts.apis.io/axonaut/hosts/axonaut-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axonaut-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://axonaut.com/mentions-legales
- group: start
  title: ''
  type: Login
  url: https://axonaut.com/login
- group: auth
  href: https://artifacts.apis.io/axonaut/security/axonaut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axonaut-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axonaut.com/
- group: docs
  title: ''
  type: Documentation
  url: https://axonaut.com/content/fonctionnalites
- group: commercial
  title: ''
  type: Pricing
  url: https://axonaut.com/content/prix
- group: company
  title: ''
  type: Blog
  url: https://axonaut.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.axonaut.com/
coverage:
  checked: '2026-11-29'
  detail: No public OpenAPI or other machine‑readable contract discovered despite checking common spec locations.
  evidence:
  - status: 404
    url: https://axonaut.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Axonaut provides a comprehensive, French‑made business management software that helps small and medium enterprises streamline invoicing, accounting, CRM, project management, and HR processes. The platform offers electronic invoicing compliance, integration with thousands of tools, and a user‑friendly interface designed to reduce administrative workload. Axonaut aims to centralize all aspects of company operations, from client management to financial reporting, enabling businesses to focus on growth rather than paperwork.
image: https://axonaut.com/assets/home/images/axonaut-crm-francais-simple-abordable.jpg
layout: provider
modified: '2026-11-29'
name: Axonaut
nav: Providers
network: true
overview: 'Axonaut is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Business Management, Invoicing, and CRM.


  Axonaut''s developer surface includes documentation, pricing, engineering blog, support, and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 17.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.16
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 17.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axonaut/axonaut-2026-12-08T193559.png
security:
- kind: domain-security
  name: Axonaut Domain Security
  slug: axonaut-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: axonaut
tags:
- Company
- Software-as-a-Service
- Business Management
- Invoicing
- CRM
website: https://axonaut.com/
---
