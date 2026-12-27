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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Sengi AI platform
  name: Sengi API
  slug: sengi-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sengi-ai/llms/sengi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sengi-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/sengi-ai/hosts/sengi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sengi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sengi-ai/vendors/sengi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sengi-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sengi.ai/
- group: start
  title: ''
  type: Login
  url: https://app.sengi.ai/login/google?return_to=%2Faccount
- group: auth
  href: https://artifacts.apis.io/sengi-ai/security/sengi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sengi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sengi.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://sengi.ai/setup/
- group: start
  title: ''
  type: GettingStarted
  url: https://sengi.ai/tutorials/
- group: operate
  title: ''
  type: Support
  url: https://sengi.ai/troubleshooting/
- group: company
  title: ''
  type: Blog
  url: https://sengi.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sengi.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sengi.ai/privacy/
created: '2026-11-24'
description: Sengi provides an AI‑powered candidate sourcing platform for recruiters tackling hard‑to‑fill roles. Leveraging large language models like Claude and ChatGPT, Sengi automates the search, verification, and shortlisting of candidates, delivering a ready‑to‑contact longlist. The service integrates with existing AI assistants, offers resources such as free longlists, talent‑pool insights, and hiring‑manager simulators, and emphasizes compliance with German privacy regulations.
image: https://sengi.ai/opengraph-image.png
layout: provider
modified: '2026-11-24'
name: Sengi
nav: Providers
network: true
overview: 'Sengi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Recruiting, Candidate Sourcing, Automation, and German Compliance.


  Sengi''s developer surface includes documentation, getting-started guide, support, engineering blog, and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 18.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sengi Domain Security
  slug: sengi-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sengi-ai
tags:
- Artificial Intelligence
- Recruiting
- Candidate Sourcing
- Automation
- German Compliance
website: https://sengi.ai/
---
