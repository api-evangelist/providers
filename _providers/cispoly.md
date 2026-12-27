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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/cispoly/hosts/cispoly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cispoly-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cispoly.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cispoly
- group: auth
  href: https://artifacts.apis.io/cispoly/security/cispoly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cispoly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cispoly.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.cispoly.com
  - status: 403
    url: https://equityzen.com/company/cispoly
  reason: no-developer-program
  state: none
created: '2026-10-08'
description: 'Cispoly is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://www.cispoly.com/hero/becca-tapert-u5e1kqW6E3M.jpg
layout: provider
modified: '2026-10-08'
name: Cispoly
nav: Providers
network: true
overview: 'Cispoly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Gynecologic Oncology, DNA Methylation Diagnostics, Early Cancer Screening, Non‑invasive Testing, and Women''s Health.


  Cispoly''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.18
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
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 4.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cispoly/cispoly-2026-11-03T124222.png
security:
- kind: domain-security
  name: Cispoly Domain Security
  slug: cispoly-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: cispoly
tags:
- Gynecologic Oncology
- DNA Methylation Diagnostics
- Early Cancer Screening
- Non‑invasive Testing
- Women's Health
website: https://www.cispoly.com
---
