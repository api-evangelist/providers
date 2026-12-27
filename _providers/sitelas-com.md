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
    agent_skills: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/sitelas-com/plans/sitelas-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sitelas-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sitelas-com/well-known/sitelas-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sitelas-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sitelas-com/hosts/sitelas-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sitelas-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sitelas-com/vendors/sitelas-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sitelas-com-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://sitelas.com/templates/console
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sitelas.com/for/developers
- group: auth
  href: https://artifacts.apis.io/sitelas-com/security/sitelas-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitelas-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sitelas.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sitelas.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sitelas.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sitelas.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sitelas.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://sitelas.com/blog
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.sitelas.com/api/mcp
  - status: 401
    url: https://sitelas.com/api/mcp
  - status: 200
    url: https://sitelas.com/
  reason: partner-login
  state: gated
created: '2026-11-25'
description: Sitelas is an AI‑powered website builder that lets users create, customize, and host professional sites using large language models like Claude and ChatGPT. Operated by Code Axiom LLC in Texas, the service offers a range of templates for businesses such as restaurants, contractors, and salons, and provides AI‑driven editing, publishing, and ongoing updates. Users can manage content, receive a subdomain, and integrate AI agents for continuous site improvements, with a free tier and paid plans starting at $9 per month.
image: https://sitelas.com/og-image.png
layout: provider
modified: '2026-11-25'
name: Sitelas
nav: Providers
network: true
overview: 'Sitelas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Website Builder, Software-as-a-Service, Templates, and Automation.


  Sitelas'' developer surface includes sandbox, documentation, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Sitelas Plans Pricing
  plan_count: 3
  slug: sitelas-com-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 20.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.64
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    mcp: derived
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
  name: Sitelas Domain Security
  slug: sitelas-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sitelas-com
tags:
- Artificial Intelligence
- Website Builder
- Software-as-a-Service
- Templates
- Automation
website: https://sitelas.com/
---
