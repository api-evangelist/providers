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
- description: 'Socrata-hosted open data API for the Generalitat de Catalunya catalog: SODA dataset resources (/resource/{id}.json), the Discovery API (/api/catalog/v1), dataset metadata (/api/views/metadata/v1/{id})'
  name: Generalitat de Catalunya Open Data API
  slug: open-data
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/gencat-cat/conformance/gencat-cat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gencat-cat-conformance.yml
- group: other
  href: https://artifacts.apis.io/gencat-cat/hosts/gencat-cat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gencat-cat-hosts.yml
- group: other
  href: https://artifacts.apis.io/gencat-cat/vendors/gencat-cat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gencat-cat-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://analisi.transparenciacatalunya.cat
- group: docs
  title: ''
  type: Documentation
  url: https://web.gencat.cat/ca/generalitat/dades-indicadors/dades-obertes/com-reutilitzar-informacio
- group: commercial
  title: ''
  type: License
  url: https://web.gencat.cat/ca/generalitat/dades-indicadors/dades-obertes/llicencies
- group: commercial
  title: ''
  type: TermsOfService
  url: https://web.gencat.cat/ca/avis-legal
- group: start
  title: ''
  type: Login
  url: https://analisi.transparenciacatalunya.cat/login
- group: other
  title: ''
  type: RSS
  url: https://analisi.transparenciacatalunya.cat/catalog.rss
- group: auth
  href: https://artifacts.apis.io/gencat-cat/security/gencat-cat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gencat-cat-domain-security.yml
created: '2026-11-10'
description: The Generalitat de Catalunya is the government of Catalonia. Its open data platform, the Portal de dades obertes (analisi.transparenciacatalunya.cat), runs on Socrata and publishes over a thousand public datasets with anonymous REST access through the Socrata SODA and Discovery APIs, an OData v4 service with a published $metadata document, and a DCAT (Project Open Data v1.1) data.json catalog, all under the Llicencia oberta d'us d'informacio - Catalunya.
image: https://analisi.transparenciacatalunya.cat/stylesheets/images/common/socrata_logo_square.png
layout: provider
modified: '2026-11-10'
name: Generalitat de Catalunya
nav: Providers
network: true
overview: 'Generalitat de Catalunya is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Open Data, Catalonia, Transparency, and OData.


  Generalitat de Catalunya''s developer surface includes documentation and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 13.3
      score: 9.4
      weight: 0.15
    base: 14.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gencat-cat/gencat-cat-2026-12-08T211550.png
security:
- kind: domain-security
  name: Generalitat de Catalunya Domain Security
  slug: gencat-cat-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: gencat-cat
tags:
- Government
- Open Data
- Catalonia
- Transparency
- OData
- Socrata
- Public Sector
website: https://analisi.transparenciacatalunya.cat
---
