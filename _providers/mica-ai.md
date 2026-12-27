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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mica-ai/well-known/mica-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mica-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mica-ai/hosts/mica-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mica-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mica-ai/vendors/mica-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mica-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mica-ai/security/mica-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mica-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usemica.com/
- group: company
  title: ''
  type: Blog
  url: https://www.usemica.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mica-ai/
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/mica-ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usemica.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usemica.com/terms
- group: other
  title: ''
  type: Cookies
  url: https://www.usemica.com/cookies
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://usemica.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Mica AI is an AI‑powered workflow automation platform that captures, refines, and shares the knowledge embedded in your team’s day‑to‑day processes. By turning repetitive tasks and expert know‑how into reusable “skills,” Mica ensures that critical operational knowledge stays within the organization, improves over time with use, and is accessible to any employee via integrated AI assistants. Backed by Y Combinator, the company helps enterprises prevent knowledge loss, reduce onboarding time, and increase efficiency across support, sales, and engineering functions.
image: https://www.usemica.com/opengraph-image.jpeg?opengraph-image.2e337crelvwep.jpeg
layout: provider
modified: '2026-12-21'
name: Mica AI
nav: Providers
network: true
overview: 'Mica AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Knowledge Management, and Workflows.


  Mica AI''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.92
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
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mica AI Domain Security
  slug: mica-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mica-ai
tags:
- Company
- Artificial Intelligence
- Automation
- Knowledge Management
- Workflows
website: https://usemica.com/
---
