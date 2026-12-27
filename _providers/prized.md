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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: true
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
  score: 7.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/prized/plans/prized-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prized-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/prized/security/prized-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prized-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prized.dev
- group: commercial
  title: ''
  type: Pricing
  url: https://prized.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://prized.dev/sign-in
- group: start
  title: ''
  type: Login
  url: https://prized.dev/sign-in
- group: company
  title: ''
  type: Blog
  url: https://prized.dev/blog/backed-by-y-combinator
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prized.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prized.dev/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/prized/terms/prized-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prized-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prized/privacy/prized-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prized-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://prized.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://prized.dev/.well-known/skills/index.json
created: '2026-07-17'
description: Prized is an AI-powered platform that lets non-technical operations, support, and finance teams build, deploy, and share secure internal tools without engineering. Users describe a workflow in natural language (or bring their own coding agent such as Claude Code) and Prized builds real software on company data that is pre-connected and scoped, with least-privilege database access per tool, credential isolation, outbound-traffic proxying, and an audit trail on every access. Tools deploy behind corporate authentication and connect to 20+ services including Salesforce, Postgres, Slack, Stripe, and Notion. Prized is a Y Combinator (Summer 2026) company founded by Hudson Griffith and Marinos Eliades, both formerly of Gander (YC F24, acquired by Archer Aviation). Added to the API Evangelist network via the VC-portfolio pipeline and enriched from the company's public web surface.
image: https://prized.dev
layout: provider
modified: '2026-07-20'
name: Prized
nav: Providers
network: true
overview: 'Prized is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Internal Tools, Artificial Intelligence, Low-Code, and No-Code.


  Prized''s developer surface includes pricing, signup flow, engineering blog, and 10 more developer resources.'
plans:
- name: Prized Plans Pricing
  plan_count: 4
  slug: prized-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 21.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prized/prized-2026-09-02T152049.png
security:
- kind: domain-security
  name: Prized Domain Security
  slug: prized-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prized
tags:
- Company
- Internal Tools
- Artificial Intelligence
- Low-Code
- No-Code
- Automation
- Developer Tools
- Data Integration
- Security
- Audit
website: https://prized.dev
---
