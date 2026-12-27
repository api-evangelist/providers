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
- group: design
  href: https://artifacts.apis.io/retape/conformance/retape-conformance.yml
  title: ''
  type: Conformance
  url: conformance/retape-conformance.yml
- group: other
  href: https://artifacts.apis.io/retape/hosts/retape-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/retape-hosts.yml
- group: build
  href: https://artifacts.apis.io/retape/integrations/retape-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/retape-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/retape/vendors/retape-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/retape-vendors.yml
- group: auth
  href: https://artifacts.apis.io/retape/security/retape-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/retape-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://retape.ai/
- group: company
  title: ''
  type: Blog
  url: https://retape.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://retape.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://retape.ai/legal/terms
- group: company
  title: ''
  type: About
  url: https://retape.ai/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/retape
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://retape.ai/legal/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: 'Retape sells Resolve, a debt-settlement CRM with AI agents, only as a demo-booked product: retape.ai links no docs, API reference, pricing or integrations page (/docs, /api, /integrations, /pricing all 404), no api/docs/app subdomain resolves, and the homepage mentions integrations only as prose (Five9, NICE CXone, payment processors, lead vendors posting leads in).'
  evidence:
  - status: 200
    url: https://retape.ai/
  - status: 404
    url: https://retape.ai/docs
  - status: 404
    url: https://retape.ai/api
  - status: 404
    url: https://retape.ai/integrations
  - status: 404
    url: https://retape.ai/pricing
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Retape (retape.ai, operated by Merse, Inc.) is a Y Combinator-backed company building Resolve, a CRM for debt settlement companies with AI workers: Nina, an AI sales agent that calls and follows up with new leads; Penny, an AI servicing agent that answers clients and chases settlement approvals; Sonar, an AI call reviewer for compliance and coaching; and Sage, an AI data analyst. Resolve works alongside contact centers such as Five9 and NICE CXone and integrates with debt settlement payment processors. Retape publishes no public API, developer documentation or SDK.'
image: https://retape.ai/opengraph-image?de8b247bdefb75fe
layout: provider
modified: '2026-12-23'
name: Retape
nav: Providers
network: true
overview: 'Retape is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Debt Settlement, CRM, AI Workforce, Compliance, and Payment Processor.


  Retape''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Retape Plans Pricing
  plan_count: 0
  slug: retape-plans-pricing
random_paper: 1
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.47
      facet: regulatory
      mean: 19.5
      score: 16.4
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Retape Domain Security
  slug: retape-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: retape
tags:
- Debt Settlement
- CRM
- AI Workforce
- Compliance
- Payment Processor
- Lead Routing
website: https://retape.ai/
---
