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
api_count: 1
apis:
- description: API documented at https://gdlivre.com/docs covering accounting operations such as bookkeeping, bank synchronization, VAT handling, and FEC export.
  name: Grand Livre API
  slug: grand-livre-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/gdlivre-com/vendors/gdlivre-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gdlivre-com-vendors.yml
- group: agent
  href: https://artifacts.apis.io/gdlivre-com/llms/gdlivre-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gdlivre-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gdlivre-com/well-known/gdlivre-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gdlivre-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gdlivre-com/hosts/gdlivre-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gdlivre-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/gdlivre-com/security/gdlivre-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gdlivre-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gdlivre.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gdlivre.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gdlivre.com/docs
coverage:
  checked: '2026-11-09'
  detail: Documentation is provided as HTML pages without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://gdlivre.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Grand Livre offers a free, web‑based accounting software for French micro‑businesses (EURL, SASU, SARL). It provides double‑entry bookkeeping, bank synchronization, VAT handling, and export of the French FEC file. Hosted in Europe with daily backups, it targets small enterprises and freelancers, emphasizing data security and zero cost.
image: https://gdlivre.com/og/cover.png
layout: provider
modified: '2026-11-09'
name: Grand Livre
nav: Providers
network: true
overview: 'Grand Livre is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Software-as-a-Service, Free, French, and Small Business.


  Grand Livre''s developer surface includes documentation and 7 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 10.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.06
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gdlivre-com/gdlivre-com-2026-12-08T211457.png
security:
- kind: domain-security
  name: Grand Livre Domain Security
  slug: gdlivre-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: gdlivre-com
tags:
- Accounting
- Software-as-a-Service
- Free
- French
- Small Business
website: https://gdlivre.com/
---
