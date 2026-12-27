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
    event_surface_described: documented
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
  score: 1.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/emergent/plans/emergent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emergent-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/emergent/llms/emergent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emergent-llms.txt
- group: other
  href: https://artifacts.apis.io/emergent/hosts/emergent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emergent-hosts.yml
- group: other
  href: https://artifacts.apis.io/emergent/vendors/emergent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emergent-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://emergent.sh/glossary/webhook
- group: start
  title: ''
  type: SignUp
  url: https://emergent.sh/glossary/register-tokens
- group: commercial
  title: ''
  type: Pricing
  url: https://emergent.sh/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://emergent.sh/news
- group: company
  title: ''
  type: Blog
  url: https://emergent.sh/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.emergent.sh/
- group: auth
  href: https://artifacts.apis.io/emergent/security/emergent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emergent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emergent.sh/
coverage:
  checked: '2026-12-01'
  detail: Developer portal pages render via JavaScript and provide no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://dev.emergent.sh/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Emergent is an AI‑powered development platform that enables users to create web applications, mobile apps, SaaS tools, and other digital products without writing code. By describing the desired functionality in natural language, Emergent’s AI handles coding, design, and deployment, offering a fast, low‑cost way to launch MVPs and full‑scale applications. The platform includes a suite of builders for websites, landing pages, forms, surveys, dashboards, CRMs, and automation, targeting creators, small businesses, and enterprises seeking rapid development.
layout: provider
modified: '2026-12-01'
name: Emergent
nav: Providers
network: true
overview: 'Emergent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Low-Code, No-Code, Web App, and Mobile App.


  Emergent''s developer surface includes signup flow, pricing, engineering blog, documentation, and 8 more developer resources.'
plans:
- name: Emergent Plans Pricing
  plan_count: 5
  slug: emergent-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 17.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 53.6
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Emergent Domain Security
  slug: emergent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emergent
tags:
- Artificial Intelligence
- Low-Code
- No-Code
- Web App
- Mobile App
website: https://emergent.sh/
---
