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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/adalat-ai/hosts/adalat-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adalat-ai-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://www.adalat.ai/security
- group: company
  title: ''
  type: Blog
  url: https://www.adalat.ai/blog
- group: auth
  href: https://artifacts.apis.io/adalat-ai/security/adalat-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adalat-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adalat.ai/
coverage:
  checked: '2026-12-07'
  detail: No public developer documentation or API reference pages were found on the company's website.
  evidence:
  - status: 200
    url: https://adalat.ai/
  reason: no-developer-program
  state: none
created: '2026-12-06'
description: Adalat AI is revolutionizing courts with cutting‑edge artificial intelligence solutions that eliminate delays, streamline judicial workflows, and ensure timely justice for all. By providing end‑to‑end justice tech, the platform automates case management, evidence analysis, and decision support, helping courts operate more efficiently and transparently. The company aims to make legal processes faster, more accessible, and less error‑prone, leveraging machine learning, natural language processing, and secure cloud infrastructure.
image: https://framerusercontent.com/images/NG1iI6d515nZkQKNJFJ7HUflZnI.png
layout: provider
modified: '2026-12-06'
name: Adalat AI
nav: Providers
network: true
overview: 'Adalat AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Justice Tech, Legal AI, Government Solutions, and Case Management.


  Adalat AI''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 13.3
      score: 8.9
      weight: 0.15
    base: 5.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 9.5
  previous_composite: 5.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adalat-ai/adalat-ai-2026-12-08T091000.png
security:
- kind: domain-security
  name: Adalat AI Domain Security
  slug: adalat-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adalat-ai
tags:
- Justice Tech
- Legal AI
- Government Solutions
- Case Management
website: https://adalat.ai/
---
