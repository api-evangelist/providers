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
api_count: 1
apis:
- description: Regology provides a global regulatory compliance platform accessible via its developer portal.
  name: Regology API
  slug: regology-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/regology/hosts/regology-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/regology-hosts.yml
- group: other
  href: https://artifacts.apis.io/regology/vendors/regology-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/regology-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://regology.com/register-a-deal
- group: auth
  href: https://artifacts.apis.io/regology/security/regology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://regology.com/
- group: docs
  title: ''
  type: Documentation
  url: https://regology.com/platform
- group: commercial
  title: ''
  type: Pricing
  url: https://regology.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://regology.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://regology.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://regology.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://regology.com/request-a-demo
coverage:
  checked: '2026-12-20'
  detail: Developer portal provides HTML docs but no OpenAPI or other machine-readable spec was found.
  evidence:
  - status: 403
    url: https://api.regology.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Regology provides a global regulatory compliance lifecycle platform that helps businesses track, manage, and automate compliance across jurisdictions. The platform offers agents for regulatory change monitoring, compliance workflow automation, and regulatory research, supporting industries such as finance, crypto, energy, gaming, healthcare, and technology. Users can request demos, explore pricing, and integrate with existing systems via the platform’s APIs and integrations.
image: https://cdn.prod.website-files.com/663379b068243e81cd1bd4fd/686bd05000f214655324f3c2_Homepage%20%20Open%20Graph.svg
layout: provider
modified: '2026-12-20'
name: Regology
nav: Providers
network: true
overview: 'Regology is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Regulatory Compliance, Compliance Automation, AI Agents, RegTech, and Global Regulations.


  Regology''s developer surface includes signup flow, documentation, pricing, engineering blog, getting-started guide, and 6 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.95
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Regology Domain Security
  slug: regology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: regology
tags:
- Regulatory Compliance
- Compliance Automation
- AI Agents
- RegTech
- Global Regulations
- Industry‑agnostic
website: https://regology.com/
---
