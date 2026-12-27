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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for TraceFlow Labs services
  name: TraceFlow Labs API
  slug: traceflow-labs-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/traceflowlabs-com/llms/traceflowlabs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/traceflowlabs-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/traceflowlabs-com/well-known/traceflowlabs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/traceflowlabs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/traceflowlabs-com/hosts/traceflowlabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/traceflowlabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/traceflowlabs-com/vendors/traceflowlabs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/traceflowlabs-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://traceflowlabs.com/cgu
- group: auth
  href: https://artifacts.apis.io/traceflowlabs-com/security/traceflowlabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traceflowlabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://traceflowlabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://traceflowlabs.com/a-propos
- group: company
  title: ''
  type: Blog
  url: https://traceflowlabs.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://traceflowlabs.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://traceflowlabs.com/privacy
- group: commercial
  title: ''
  type: Legal
  url: https://traceflowlabs.com/legal
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 0
    url: https://api.traceflowlabs.com/openapi.json
  - status: 404
    url: https://lens.traceflowlabs.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TraceFlow Labs is a software publisher based in Cotonou, Benin, specializing in offline‑first professional applications for African and international enterprises. Their solutions include TraceFlow Chain for lot traceability and food safety (ISO 22000, HACCP), TraceFlow Lens for free website visibility audits, and custom SaaS tools. They support multi‑platform (Windows, macOS, Linux, Android) and multilingual (French, English, Portuguese, Arabic) deployments, with local payment options like mobile money and cards, targeting factories, cooperatives, exporters and SMEs.
image: https://traceflowlabs.com/brand/labs-icon.png
layout: provider
modified: '2026-11-26'
name: TraceFlow Labs
nav: Providers
network: true
overview: 'TraceFlow Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software, Offline-First, Traceability, Food Safety, and Africa.


  TraceFlow Labs'' developer surface includes documentation, engineering blog, legal docs, and 9 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.16
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - benin
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TraceFlow Labs Domain Security
  slug: traceflowlabs-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: traceflowlabs-com
tags:
- Software
- Offline-First
- Traceability
- Food Safety
- Africa
website: https://traceflowlabs.com/
---
