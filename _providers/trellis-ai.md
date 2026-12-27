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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.runtrellis.com/
- group: other
  href: https://artifacts.apis.io/trellis-ai/hosts/trellis-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trellis-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/trellis-ai/security/trellis-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trellis-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runtrellis.com/
- group: company
  title: ''
  type: Blog
  url: https://runtrellis.com/blog
- group: start
  title: ''
  type: Login
  url: https://portal.runtrellis.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runtrellis.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runtrellis.com/terms
- group: company
  title: ''
  type: Careers
  url: https://careers.runtrellis.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/runtrellis
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://runtrellis.com/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Trellis pivoted to selling healthcare AI agents by demo; its former developer docs host docs.runtrellis.com now redirects to the marketing homepage, api.runtrellis.com no longer resolves in DNS, and portal.runtrellis.com is an invitation-only customer login.
  evidence:
  - status: 200
    url: https://docs.runtrellis.com/
  - status: 200
    url: https://portal.runtrellis.com/
  - status: 404
    url: https://runtrellis.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Trellis AI (Trellis Insights Inc.) is a San Francisco company out of the Stanford AI Lab, backed by Y Combinator (Winter 2024), that builds self-improving AI agents for specialty healthcare providers, automating referral intake, prior authorization and the administrative workflow that moves patients from prescription to therapy. It sells by demo and does not publish a public developer API; its customer portal is invitation-only.
image: https://framerusercontent.com/images/R0Nil3ptkRVcuIgbYeLaxY087k.png
layout: provider
modified: '2026-12-24'
name: Trellis AI
nav: Providers
network: true
overview: 'Trellis AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, AI Agents, and Prior Authorization.


  Trellis AI''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Trellis AI Plans Pricing
  plan_count: 0
  slug: trellis-ai-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Trellis AI Rate Limits
  slug: trellis-ai-rate-limits
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 12.1
      score: 11.0
      weight: 0.15
    base: 12.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trellis AI Domain Security
  slug: trellis-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trellis-ai
tags:
- Company
- Healthcare
- Artificial Intelligence
- AI Agents
- Prior Authorization
- Workflow Automation
website: https://runtrellis.com/
---
