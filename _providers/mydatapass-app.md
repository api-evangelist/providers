---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for MyDataPass platform, providing data access, portability, and exit management operations.
  name: MyDataPass API
  slug: mydatapass-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mydatapass-app/plans/mydatapass-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mydatapass-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mydatapass-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mydatapass-app/llms/mydatapass-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mydatapass-app-llms.txt
- group: other
  href: https://artifacts.apis.io/mydatapass-app/hosts/mydatapass-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mydatapass-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/mydatapass-app/vendors/mydatapass-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mydatapass-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://mydatapass.app/platform/login
- group: auth
  href: https://artifacts.apis.io/mydatapass-app/security/mydatapass-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mydatapass-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mydatapass.app/
- group: docs
  title: ''
  type: Documentation
  url: https://mydatapass.app/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mydatapass.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mydatapass.app/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://mydatapass.app/pricing
coverage:
  checked: '2026-11-20'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://mydatapass.app/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MyDataPass provides a platform for businesses to manage data access, portability, and exit strategies in compliance with regulations such as DORA, NIS2, GDPR, and the EU Data Act. The service offers tools for providers and customers to track data permissions, ensure secure off‑boarding, and generate verifiable evidence for auditors without writing to client systems. It includes a free signup, pricing plans, and detailed guides on security questionnaires, data export, and off‑boarding processes, aiming to simplify regulatory compliance and data lifecycle management for enterprises across the EU and UK.
image: https://mydatapass.app/opengraph-image?b52c22bec005ba40
layout: provider
modified: '2026-11-18'
name: MyDataPass
nav: Providers
network: true
overview: 'MyDataPass is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Compliance, Data Management, Software-as-a-Service, and EU-Regulation.


  MyDataPass'' developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: MyDataPass Plans Pricing
  plan_count: 4
  slug: mydatapass-app-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 21.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MyDataPass Domain Security
  slug: mydatapass-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mydatapass-app
tags:
- Company
- Data Compliance
- Data Management
- Software-as-a-Service
- EU-Regulation
- Privacy
website: https://mydatapass.app/
---
