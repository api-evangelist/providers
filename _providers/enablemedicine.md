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
- description: API documentation is available at the provider's docs site, but no machine‑readable contract (OpenAPI, GraphQL, AsyncAPI, etc.) was found.
  name: Enablemedicine API
  slug: enablemedicine-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/enablemedicine/well-known/enablemedicine-manual-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enablemedicine-manual-security.txt
- group: agent
  href: https://artifacts.apis.io/enablemedicine/well-known/enablemedicine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enablemedicine-well-known.yml
- group: other
  href: https://artifacts.apis.io/enablemedicine/hosts/enablemedicine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enablemedicine-hosts.yml
- group: other
  href: https://artifacts.apis.io/enablemedicine/vendors/enablemedicine-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enablemedicine-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.enablemedicine.com/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enablemedicine.com/legal/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.enablemedicine.com/
- group: auth
  href: https://artifacts.apis.io/enablemedicine/security/enablemedicine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enablemedicine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enablemedicine.com
coverage:
  checked: '2026-12-01'
  detail: Documentation is public but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were discovered despite probing known hosts.
  evidence:
  - status: 200
    url: https://docs.enablemedicine.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Enablemedicine provides an integrated, AI‑ready index of clinical, spatial, cellular and molecular data spanning over twenty disease areas. The platform licenses curated, quality‑controlled datasets to support drug discovery, translational research and data‑AI teams, enabling answers to complex biomedical questions that fragmented single‑use datasets cannot address. It aggregates data from hundreds of studies, clinical sites and millions of cells and patients, offering a living, extensible resource for the biomedical community.
image: https://cdn.prod.website-files.com/65c7cae4973ab6a55330690a/65e9e1329ecc73eb3a118b78_OG.webp
layout: provider
modified: '2026-12-01'
name: Enablemedicine
nav: Providers
network: true
overview: 'Enablemedicine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Biomedical, Data, and Healthcare.


  Enablemedicine''s developer surface includes documentation and 8 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 13.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.08
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 13.1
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
security:
- kind: domain-security
  name: Enablemedicine Domain Security
  slug: enablemedicine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enablemedicine
tags:
- Company
- Artificial Intelligence
- Biomedical
- Data
- Healthcare
website: https://www.enablemedicine.com
---
