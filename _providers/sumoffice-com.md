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
- group: agent
  href: https://artifacts.apis.io/sumoffice-com/llms/sumoffice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sumoffice-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sumoffice-com/hosts/sumoffice-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sumoffice-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sumoffice-com/vendors/sumoffice-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sumoffice-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sumoffice.com/terms.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sumoffice.com/reference/sumdoc/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sumoffice.com/reference/sumdoc/dto-edit-page
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sumoffice.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sumoffice
- group: auth
  href: https://artifacts.apis.io/sumoffice-com/security/sumoffice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sumoffice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sumoffice.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://docs.sumoffice.com/mcp
  - status: 403
    url: https://sumoffice.com/mcp
  - status: 200
    url: https://sumoffice.com/
  reason: no-developer-program
  state: none
created: '2026-11-25'
description: SumOffice provides a sovereign, on‑premise office suite that can open any Excel, Word, or PowerPoint file without Microsoft Office. It runs a Rust‑based engine that preserves macros, Power Query, and complex formulas, offering web, desktop, mobile, and server integrations. The suite includes SumDoc, SumSheet, and SumSlide editors, available across iOS, Android, macOS, Windows, and Linux, and can be embedded via a WebView for custom applications. Documentation and quick‑start guides are provided for developers to integrate the engine into Nextcloud or other platforms.
image: https://sumoffice.com/og.png
layout: provider
modified: '2026-11-25'
name: SumOffice
nav: Providers
network: true
overview: 'SumOffice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Office, On-Premises, Document Engine, Integration, and Software-as-a-Service.


  SumOffice''s developer surface includes API reference, getting-started guide, documentation, and 7 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 13.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SumOffice Domain Security
  slug: sumoffice-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sumoffice-com
tags:
- Office
- On-Premises
- Document Engine
- Integration
- Software-as-a-Service
website: https://sumoffice.com/
---
