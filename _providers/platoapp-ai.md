---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/platoapp-ai/hosts/platoapp-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/platoapp-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/platoapp-ai/integrations/platoapp-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/platoapp-ai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/platoapp-ai/security/platoapp-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/platoapp-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://platoapp.ai/en
- group: company
  title: ''
  type: Blog
  url: https://platoapp.ai/en/blog
- group: start
  title: ''
  type: Login
  url: https://app.platoapp.ai/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://platoapp.ai/en/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://platoapp.ai/en/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/platoapp/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://platoapp.ai/en/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://platoapp.ai/en/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Plato sells a field sales app whose ERP integration is built by its own engineering team from pre-built connectors; the site (platoapp.ai, read through a SiteGround captcha via browser render) links no developer docs, API reference or pricing, and the only API host seen, api.platoapp.ai, is undocumented and answers only a bare service banner.
  evidence:
  - status: 202
    url: https://platoapp.ai/en/product/automation-and-infrastructure/erp-integration
  - status: 202
    url: https://platoapp.ai/en
  - status: 200
    url: https://api.platoapp.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Plato is an AI-powered field sales app for B2B distributors and wholesalers (HVAC and sanitary, technical wholesale, electrical, construction materials, automotive parts), built by DM Technologies GmbH in Berlin. It helps outside and inside sales teams plan visits, surface customers needing attention from ERP data, search items with live price and stock, and turn voice notes into visit reports. Plato connects to a customer's ERP through pre-built connectors set up by its own engineering team; it does not publish a public developer API. Backed by Atomico.
layout: provider
modified: '2026-12-23'
name: Plato
nav: Providers
network: true
overview: 'Plato is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Field Sales, Wholesale, and Distribution.


  Plato''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Plato Plans Pricing
  plan_count: 0
  slug: platoapp-ai-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Plato Rate Limits
  slug: platoapp-ai-rate-limits
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 8.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.34
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plato Domain Security
  slug: platoapp-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: platoapp-ai
tags:
- Company
- Sales
- Field Sales
- Wholesale
- Distribution
- ERP Integration
- Artificial Intelligence
- CRM
website: https://platoapp.ai/en
---
