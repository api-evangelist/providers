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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/getagentwiki-com/well-known/getagentwiki-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getagentwiki-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getagentwiki-com/hosts/getagentwiki-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getagentwiki-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getagentwiki-com/vendors/getagentwiki-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getagentwiki-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getagentwiki.com/terms
- group: auth
  title: ''
  type: Security
  url: https://getagentwiki.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getagentwiki.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://getagentwiki.com/blog
- group: auth
  href: https://artifacts.apis.io/getagentwiki-com/security/getagentwiki-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getagentwiki-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getagentwiki.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://getagentwiki.com/mcp
  - status: 200
    url: https://getagentwiki.com/
  reason: partner-login
  state: gated
created: '2026-11-09'
description: Agent Wiki provides a shared project memory platform for teams and AI agents like Claude. It offers a centralized wiki per client project where teammates and AI can read and write decisions, plans, and notes, ensuring context is retained across chats and collaborations. The service includes export to markdown, no lock‑in, and features for project organization, branding, and workflow tracking, aiming to eliminate the knowledge loss that occurs when new hires or agents start without prior context.
image: https://getagentwiki.com/og.png
layout: provider
modified: '2026-11-09'
name: Agent Wiki
nav: Providers
network: true
overview: 'Agent Wiki is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Collaboration, Knowledge Management, and Wiki.


  Agent Wiki''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 9.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 10.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getagentwiki-com/getagentwiki-com-2026-12-08T211939.png
security:
- kind: domain-security
  name: Agent Wiki Domain Security
  slug: getagentwiki-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getagentwiki-com
tags:
- Company
- Artificial Intelligence
- Collaboration
- Knowledge Management
- Wiki
website: https://getagentwiki.com/
---
