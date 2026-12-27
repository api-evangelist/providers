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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/juribase-com-br/hosts/juribase-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/juribase-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/juribase-com-br/vendors/juribase-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/juribase-com-br-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://juribase.com.br/blog
- group: auth
  href: https://artifacts.apis.io/juribase-com-br/security/juribase-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juribase-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://juribase.com.br/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://juribase.com.br/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://juribase.com.br/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://juribase.com.br/
  reason: no-developer-program
  state: none
created: '2026-11-13'
description: JuriBase is a Brazilian legal‑tech platform that provides AI‑enhanced access to official jurisprudence from Brazil’s courts. Users can search, ask natural‑language questions, and receive citations linked to authentic tribunal decisions across STF, STJ, TST, TRFs and state courts. The service emphasizes verified sources, privacy (LGPD compliance), and free access without paywalls.
image: https://juribase.com.br/opengraph-image?6dd75d54e49cf2aa
layout: provider
modified: '2026-11-13'
name: JuriBase
nav: Providers
network: true
overview: 'JuriBase is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Brazil, Artificial Intelligence, Jurisprudence, and Open Data.


  JuriBase''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.5
      facet: regulatory
      mean: 13.3
      score: 10.0
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.18
  coverage:
    artifact_dirs: 8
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 8.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/juribase-com-br/juribase-com-br-2026-12-08T222140.png
security:
- kind: domain-security
  name: JuriBase Domain Security
  slug: juribase-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: juribase-com-br
tags:
- Legal Tech
- Brazil
- Artificial Intelligence
- Jurisprudence
- Open Data
website: https://juribase.com.br/
---
