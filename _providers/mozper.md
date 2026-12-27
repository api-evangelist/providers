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
- description: Mozper provides a digital financial education platform for children, with a prepaid card and app.
  name: Mozper API
  slug: mozper-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mozper/llms/mozper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mozper-llms.txt
- group: auth
  href: https://artifacts.apis.io/mozper/well-known/mozper-ayuda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mozper-ayuda-security.txt
- group: agent
  href: https://artifacts.apis.io/mozper/well-known/mozper-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mozper-well-known.yml
- group: other
  href: https://artifacts.apis.io/mozper/hosts/mozper-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mozper-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mozper.com/mx/terminos-y-condiciones-app/terminos-y-condiciones-app
- group: company
  title: ''
  type: Blog
  url: https://www.mozper.com/br/blog
- group: auth
  href: https://artifacts.apis.io/mozper/security/mozper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mozper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mozper.com/
created: '2026-12-22'
description: Mozper provides a digital financial education platform for children, offering a prepaid card and app that teach kids how to save, spend, and manage money responsibly. The service emphasizes safety, parental controls, and engaging financial lessons, aiming to foster smart financial habits from a young age.
image: https://www.mozper.com/wp-content/uploads/2023/06/Mozper_Logo.jpg
layout: provider
modified: '2026-12-22'
name: Mozper
nav: Providers
network: true
overview: 'Mozper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Mozper''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 10.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mozper Domain Security
  slug: mozper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mozper
tags:
- Company
website: https://www.mozper.com/
---
