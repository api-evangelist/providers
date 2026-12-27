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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/usehaven-ai/well-known/usehaven-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usehaven-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/usehaven-ai/hosts/usehaven-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/usehaven-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/usehaven-ai/integrations/usehaven-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/usehaven-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/usehaven-ai/vendors/usehaven-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/usehaven-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/usehaven-ai/security/usehaven-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usehaven-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usehaven.ai/
- group: company
  title: ''
  type: Blog
  url: https://blog.usehaven.ai/
- group: start
  title: ''
  type: Login
  url: https://auth.usehaven.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usehaven.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usehaven.ai/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/havenai
coverage:
  checked: '2026-12-24'
  detail: usehaven.ai links only demo, agent, customer, blog, login and legal pages with no docs, API reference or developer link; docs.usehaven.ai and api.usehaven.ai do not resolve, llms.txt 404s, and the "Haven AI Docs" GitBook belongs to haven.financial, a different company.
  evidence:
  - status: 200
    url: https://usehaven.ai/
  - status: 404
    url: https://usehaven.ai/llms.txt
  - status: 404
    url: https://usehaven.ai/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Haven AI (usehaven.ai) is a Y Combinator-backed company that trains and manages custom AI workers for property management. Its voice and text agents answer maintenance calls and leasing leads around the clock, handling work orders, after-hours emergencies, vendor dispatch and follow-up, showing coordination, troubleshooting and invoice capture inside a property manager's existing property management software. Haven publishes no public developer API or documentation; access is through its hosted product and demos.
image: https://usehaven.ai/opengraph-image.jpg
layout: provider
modified: '2026-12-24'
name: Haven AI
nav: Providers
network: true
overview: 'Haven AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Property Management, and Real Estate.


  Haven AI''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Haven AI Plans Pricing
  plan_count: 0
  slug: usehaven-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Haven AI Rate Limits
  slug: usehaven-ai-rate-limits
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Haven AI Domain Security
  slug: usehaven-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: usehaven-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Property Management
- Real Estate
- Voice AI
- Leasing
- Maintenance
website: https://usehaven.ai/
---
