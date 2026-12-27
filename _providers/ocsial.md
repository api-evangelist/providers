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
- group: company
  title: ''
  type: Website
  url: https://ocsial.com/
- group: other
  title: ''
  type: ProductSite
  url: https://tuball.com/
- group: company
  title: ''
  type: About
  url: https://ocsial.com/about/
- group: company
  title: ''
  type: Blog
  url: https://ocsial.com/press-room/
- group: operate
  title: ''
  type: Contact
  url: https://ocsial.com/contacts/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ocsial.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ocsial.com/terms-of-use/
- group: commercial
  title: ''
  type: LegalNotice
  url: https://ocsial.com/legal-notice/
- group: company
  title: ''
  type: Careers
  url: https://ocsial.com/careers/
- group: company
  title: ''
  type: Partners
  url: https://ocsial.com/partners/
- group: auth
  href: https://artifacts.apis.io/ocsial/security/ocsial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ocsial-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ocsial/llms/ocsial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ocsial-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ocsial/terms/ocsial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ocsial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ocsial/privacy/ocsial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ocsial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ocsial/eligibility/ocsial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ocsial-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ocsial/data-license/ocsial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ocsial-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: OCSiAl manufactures and sells physical single wall carbon nanotube powder, concentrates and dispersions (TUBALL); its only non-marketing web system is docs.ocsial.com, which redirects to a Flexbby CRM/document-flow login rather than to any developer reference, and every OpenAPI, GraphQL, MCP, agent-card and /.well-known path probed on ocsial.com, tuball.com and docs.ocsial.com returned a hard 404.
  evidence:
  - status: 404
    url: https://ocsial.com/openapi.json
  - status: 404
    url: https://ocsial.com/.well-known/api-catalog
  - status: 404
    url: https://tuball.com/openapi.json
  - status: 200
    url: https://docs.ocsial.com/
  - status: 200
    url: https://api.github.com/orgs/OCSiAl/repos
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: OCSiAl is a Luxembourg-headquartered advanced-materials manufacturer and the world's largest industrial producer of single wall carbon nanotubes (graphene nanotubes), sold under the TUBALL brand. Founded in 2010, the company industrialised nanotube synthesis with its Graphetron reactors and now supplies TUBALL nanotubes, TUBALL MATRIX concentrates and TUBALL BATT dispersions as conductive and reinforcing additives to lithium-ion battery electrode, elastomer, thermoplastic, coating, composite and ESD-flooring producers. TUBALL was the first single wall carbon nanotube registered under EU REACH and covered by a US EPA consent order. OCSiAl operates production and dispersion facilities in Luxembourg and Serbia plus laboratories and TUBALL CENTERs in Europe and Asia, with commercial representation in more than 20 countries. It is a materials producer, not a software vendor, and publishes no public API, developer portal or SDK.
image: https://ocsial.com/static/assets/images/share/fb-share.jpg
layout: provider
modified: '2026-08-26'
name: OCSiAl
nav: Providers
network: true
overview: 'OCSiAl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advanced Materials, Nanotechnology, Carbon Nanotubes, and Chemicals.


  OCSiAl''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - luxembourg
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ocsial/ocsial-2026-09-02T150835.png
security:
- kind: domain-security
  name: OCSiAl Domain Security
  slug: ocsial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ocsial
tags:
- Company
- Advanced Materials
- Nanotechnology
- Carbon Nanotubes
- Chemicals
- Manufacturing
- Batteries
- Coatings
- Luxembourg
website: https://ocsial.com/
---
