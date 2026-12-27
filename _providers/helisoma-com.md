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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for uploading raw DNA files and retrieving analysis reports.
  name: Helisoma DNA API
  slug: helisoma-dna-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/helisoma-com/llms/helisoma-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helisoma-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/helisoma-com/well-known/helisoma-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helisoma-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/helisoma-com/hosts/helisoma-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helisoma-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/helisoma-com/vendors/helisoma-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helisoma-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helisoma.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helisoma.com/privacy.html
- group: docs
  title: ''
  type: Documentation
  url: https://helisoma.com/blog/category/guides/
- group: company
  title: ''
  type: Blog
  url: https://helisoma.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/helisoma
- group: auth
  href: https://artifacts.apis.io/helisoma-com/security/helisoma-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helisoma-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helisoma.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.helisoma.com/mcp
  - status: 200
    url: https://helisoma.com/
  reason: partner-login
  state: gated
created: '2026-11-11'
description: Helisoma provides free raw DNA analysis from 23andMe, AncestryDNA or MyHeritage files, delivering personalized wellness reports for sleep, nutrition, training and recovery. The service runs in-browser without account or card, with a one‑time $49 fee for the full report, and integrates with AI assistants like Claude, ChatGPT, Gemini and Whoop Coach.
image: https://helisoma.com/og-image.png
layout: provider
modified: '2026-11-11'
name: Helisoma
nav: Providers
network: true
overview: 'Helisoma is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include DNA, Wellness, Artificial Intelligence, Health, and Free.


  Helisoma''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 12.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helisoma-com/helisoma-com-2026-12-08T214227.png
security:
- kind: domain-security
  name: Helisoma Domain Security
  slug: helisoma-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: helisoma-com
tags:
- DNA
- Wellness
- Artificial Intelligence
- Health
- Free
website: https://helisoma.com/
---
