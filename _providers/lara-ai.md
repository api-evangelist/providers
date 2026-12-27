---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://meetlara.ai
- group: company
  title: ''
  type: Blog
  url: https://meetlara.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.meetlara.ai/support/home
- group: operate
  title: ''
  type: Contact
  url: https://meetlara.ai/contacto
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meetlara.ai/privacidad
- group: start
  title: ''
  type: Login
  url: https://app.meetlara.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meetlara
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/laraai/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/meet.lara.ai/
- group: agent
  href: https://artifacts.apis.io/lara-ai/llms/lara-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lara-ai-llms.txt
- group: design
  href: https://artifacts.apis.io/lara-ai/conformance/lara-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lara-ai-conformance.yml
- group: build
  href: https://artifacts.apis.io/lara-ai/integrations/lara-ai-integrations.yml
  title: ''
  type: Integrations
  url: integrations/lara-ai-integrations.yml
- group: auth
  href: https://artifacts.apis.io/lara-ai/security/lara-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lara-ai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/lara-ai/privacy/lara-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lara-ai-privacy-policy.yml
created: '2026-07-17'
description: 'Lara AI is an AI agent for People and HR teams, built by SIGMA PEOPLE S.R.L. in Argentina and sold across Latin America. Lara talks to every employee in the messaging tools they already use — WhatsApp, Slack, Microsoft Teams and Google Chat — and covers five modules: Employee Experience (continuous listening, custom surveys and people analytics), Helpdesk (an AI help desk the company says automates over 80% of employee FAQs and requests), Onboarding (end-to-end automated flows for new hires), Comunicaciones (personalised, scheduled and segmented employee communications) and People Analytics (dashboards and reports built from people data). It integrates with HR platforms including SAP, BambooHR, Oracle, Buk, Humand, Mandu and Rex+, and targets retail, consumer goods, technology, consulting, banking and finance, education and manufacturing. Lara AI publishes a marketing site, a Spanish help centre and a real llms.txt, but no public API program — there is no developer portal,
  API reference, OpenAPI definition or SDK.'
image: https://meetlara.ai/assets/img/lara_visma.avif
layout: provider
modified: '2026-07-19'
name: Lara AI
nav: Providers
network: true
overview: 'Lara AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Employee Experience, People Analytics, and Onboarding.


  Lara AI''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 18.8
      score: 9.8
      weight: 0.15
    base: 14.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 13.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lara-ai/lara-ai-2026-07-25T224533.png
security:
- kind: domain-security
  name: Lara AI Domain Security
  slug: lara-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lara-ai
tags:
- Company
- Human Resources
- Employee Experience
- People Analytics
- Onboarding
- Help Desk
- Internal Communications
- Artificial Intelligence
- Conversational AI
- Latin America
website: https://meetlara.ai
---
