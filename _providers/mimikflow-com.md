---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 19.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/mimikflow-com/plans/mimikflow-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mimikflow-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/mimikflow-com/integrations/mimikflow-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mimikflow-com-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mimikflow.com/terms
- group: operate
  title: ''
  type: Support
  url: https://mimikflow.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mimikflow.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mimikflow.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://mimikflow.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://mimikflow.com/blog
- group: agent
  href: https://artifacts.apis.io/mimikflow-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mimikflow-com/llms/mimikflow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mimikflow-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mimikflow-com/well-known/mimikflow-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mimikflow-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mimikflow-com/hosts/mimikflow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mimikflow-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mimikflow-com/security/mimikflow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mimikflow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mimikflow.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mimikflow.com/api/mcp
  - status: 200
    url: https://mimikflow.com/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: MimikFlow provides an AI‑driven prospecting platform that automates LinkedIn outreach, email and WhatsApp communication. The service discovers qualified leads, engages them with personalized messages, follows up automatically, and books meetings directly into users’ calendars. It offers tiered pricing, integrates with CRM tools, and includes a free trial without requiring a credit card. The platform emphasizes data privacy with a detailed privacy policy and GDPR compliance.
image: https://mimikflow.com/favicon.svg
layout: provider
modified: '2026-11-18'
name: MimikFlow
nav: Providers
network: true
overview: 'MimikFlow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sales, Lead Generation, Automation, and B2B.


  MimikFlow''s developer surface includes support, pricing, changelog, engineering blog, and 10 more developer resources.'
plans:
- name: MimikFlow Plans Pricing
  plan_count: 3
  slug: mimikflow-com-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 20.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.29
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.3
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MimikFlow Domain Security
  slug: mimikflow-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mimikflow-com
tags:
- Artificial Intelligence
- Sales
- Lead Generation
- Automation
- B2B
website: https://mimikflow.com/
---
