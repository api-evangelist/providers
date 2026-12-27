---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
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
- group: agent
  href: https://artifacts.apis.io/sennu-ai/llms/sennu-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sennu-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/sennu-ai/hosts/sennu-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sennu-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/sennu-ai/integrations/sennu-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sennu-ai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/sennu-ai/security/sennu-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sennu-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sennu.ai
- group: company
  title: ''
  type: Blog
  url: https://www.sennu.ai/insights/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sennu.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sennu-ai
coverage:
  checked: '2026-12-23'
  detail: Sennu AI sells custom-AI consulting engagements (a paid two-week workflow audit, then bespoke agents wired into each client's systems); its site, sitemap and llms.txt list only service pages, case studies, insights and a privacy policy, with no API, docs host or developer program.
  evidence:
  - status: 200
    url: https://www.sennu.ai/
  - status: 200
    url: https://www.sennu.ai/sitemap.xml
  - status: 200
    url: https://www.sennu.ai/llms.txt
  - status: 200
    url: https://www.sennu.ai/services/integration
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Sennu AI is a San Francisco AI-native consulting firm, founded in 2025 and backed by Y Combinator, that builds custom AI systems around a client''s most expensive workflow: a paid two-week workflow discovery audit, systems integration into the client''s CRM, ERP, warehouse and proprietary tools, custom agents and automations, data work, security and governance, team training and ongoing operations. It is model agnostic and names Anthropic, Salesforce and Microsoft as official partners. It sells engagements, not a public API, and publishes no developer program.'
image: https://www.sennu.ai/favicon.ico
layout: provider
modified: '2026-12-23'
name: Sennu AI
nav: Providers
network: true
overview: 'Sennu AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Services and Workflow Automation.


  Sennu AI''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Sennu AI Plans Pricing
  plan_count: 0
  slug: sennu-ai-plans-pricing
random_paper: 0
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sennu AI Domain Security
  slug: sennu-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sennu-ai
tags:
- AI Services
- Workflow Automation
website: https://www.sennu.ai
---
