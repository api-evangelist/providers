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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Provides current, next‑day and historical EDF Tempo tariff colour data for France.
  name: Tempo Colour API
  slug: tempo-colour-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/jourtempo/llms/jourtempo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jourtempo-llms.txt
- group: other
  href: https://artifacts.apis.io/jourtempo/hosts/jourtempo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jourtempo-hosts.yml
- group: other
  href: https://artifacts.apis.io/jourtempo/vendors/jourtempo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jourtempo-vendors.yml
- group: build
  href: https://artifacts.apis.io/jourtempo/packages/jourtempo-packages.yml
  title: ''
  type: SDKs
  url: packages/jourtempo-packages.yml
- group: build
  href: https://artifacts.apis.io/jourtempo/packages/jourtempo-packages.yml
  title: ''
  type: Packages
  url: packages/jourtempo-packages.yml
- group: auth
  href: https://artifacts.apis.io/jourtempo/security/jourtempo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jourtempo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jourtempo.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://jourtempo.fr/api/#english
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jourtempo.fr/confidentialite/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jourtempo.fr/mentions-legales/
coverage:
  checked: '2026-11-24'
  detail: The provider offers a public API documentation page but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract is available.
  evidence:
  - status: 200
    url: https://jourtempo.fr/api/#english
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Jour Tempo provides a free public API delivering the daily and tomorrow Tempo electricity tariff colour in France, sourced from RTE official data. The service offers JSON and CSV endpoints for current, next‑day and historical colour data without requiring an API key or account, supporting home‑automation integrations and energy‑consumption analysis.
image: https://jourtempo.fr/assets/partage.png
layout: provider
modified: '2026-11-24'
name: Jour Tempo
nav: Providers
network: true
overview: 'Jour Tempo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, France, and Electricity.


  Jour Tempo''s developer surface includes documentation and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    base: 13.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jour Tempo Domain Security
  slug: jourtempo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: jourtempo
tags:
- Company
- Energy
- France
- Electricity
website: https://jourtempo.fr/
---
