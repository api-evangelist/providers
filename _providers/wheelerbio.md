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
- group: other
  href: https://artifacts.apis.io/wheelerbio/hosts/wheelerbio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wheelerbio-hosts.yml
- group: auth
  href: https://artifacts.apis.io/wheelerbio/security/wheelerbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wheelerbio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wheelerbio.com/
- group: company
  title: ''
  type: Blog
  url: https://wheelerbio.com/news-media/
- group: operate
  title: ''
  type: Support
  url: https://wheelerbio.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wheelerbio.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://wheelerbio.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wheeler-bio/
- group: other
  title: ''
  type: Listing
  url: https://equityzen.com/company/wheelerbio
coverage:
  checked: '2026-12-25'
  detail: Wheeler Bio (wheelerbio.com) is an Oklahoma City biologics CDMO whose site links no API, developer portal or documentation, and contract discovery on wheelerbio.com and api.wheelerbio.com found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://wheelerbio.com/
  - status: 200
    url: https://wheelerbio.com/privacy-policy/
  reason: not-a-software-company
  state: none
created: '2026-12-25'
description: Wheeler Bio is a biologics contract development and manufacturing organization (CDMO) headquartered at The Ziggurat in Oklahoma City, Oklahoma, describing itself as a High-Science, High-Touch partner advancing antibody-based therapeutics from discovery to the clinic. Its ModularCMC platform covers cell line development, process and analytical development, formulation, cell banking, and cGMP drug substance and drug product manufacturing for mAbs, multispecifics, fusion proteins and ADCs. The company publishes no public API or developer documentation.
image: https://e1.nmcdn.io/assets/wheeler/wp-content/uploads/2026/06/Default-Social-Image-1200x630.webp
layout: provider
modified: '2026-12-25'
name: Wheeler Bio
nav: Providers
network: true
overview: 'Wheeler Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Biologics, CDMO, and Contract Manufacturing.


  Wheeler Bio''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.69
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
    developer_ergonomics: 7.0
    discoverability: 48.2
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
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wheeler Bio Domain Security
  slug: wheelerbio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wheelerbio
tags:
- Company
- Biotechnology
- Biologics
- CDMO
- Contract Manufacturing
- Antibodies
- Cell Line Development
- Life Sciences
website: https://wheelerbio.com/
---
