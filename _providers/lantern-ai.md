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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/lantern-ai/llms/lantern-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lantern-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/lantern-ai/well-known/lantern-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lantern-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lantern-ai/hosts/lantern-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lantern-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lantern-ai/vendors/lantern-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lantern-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.lantern.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lantern.md/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lantern.md/privacy-policy
- group: auth
  href: https://artifacts.apis.io/lantern-ai/security/lantern-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lantern-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lantern.md
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.lantern.md/openapi.json
  - status: 401
    url: https://api.lantern.md/mcp
  - status: 401
    url: https://people.lantern.md/mcp
  - status: 401
    url: https://api.lantern.md/v1/graphql
  - status: 401
    url: https://people.lantern.md/v1/graphql
  - status: 200
    url: https://lantern.md
  reason: partner-login
  state: gated
created: '2026-12-20'
description: Lantern AI is an agentic recruiting platform that connects talent sourcing, application review, AI‑driven interviews, meeting notes and hiring analytics. Its AI agents share context across the hiring workflow while human decision‑makers retain final authority. Backed by Y Combinator, Lantern AI aims to streamline hiring for modern teams with a unified, context‑rich hiring experience.
image: https://lantern.md/brand/lantern-preview-v2.png
layout: provider
modified: '2026-12-20'
name: Lantern AI
nav: Providers
network: true
overview: Lantern AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Artificial Intelligence, Hiring, and Talent.
random_paper: 3
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 10.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lantern AI Domain Security
  slug: lantern-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lantern-ai
tags:
- Company
- Recruiting
- Artificial Intelligence
- Hiring
- Talent
website: https://lantern.md
---
