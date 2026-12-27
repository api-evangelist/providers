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
    agent_skills: verified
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
    event_surface_described: documented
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
  score: 4.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal providing documentation for TOTVS APIs.
  name: TOTVS Developer Portal
  slug: totvs-developer-portal
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/totvs/hosts/totvs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/totvs-hosts.yml
- group: other
  href: https://artifacts.apis.io/totvs/vendors/totvs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/totvs-vendors.yml
- group: build
  href: https://artifacts.apis.io/totvs/packages/totvs-packages.yml
  title: ''
  type: SDKs
  url: packages/totvs-packages.yml
- group: build
  href: https://artifacts.apis.io/totvs/packages/totvs-packages.yml
  title: ''
  type: Packages
  url: packages/totvs-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.totvs.com/blog/gestao-para-assinatura-de-documentos/webhook/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.totvs.com/blog/gestao-varejista/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.totvs.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/totvs
- group: auth
  href: https://artifacts.apis.io/totvs/security/totvs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/totvs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.totvs.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.totvs.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.totvs.com/developers
- group: operate
  title: ''
  type: Support
  url: https://www.totvs.com/contato/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/totvs/engpro-advpl-tlpp-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/totvs/fluig-agent-skills
coverage:
  checked: '2026-10-14'
  detail: Developer portal pages return HTML without any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://developers.totvs.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: TOTVS is a Brazilian technology company offering software solutions for management, ERP, cloud, and digital transformation across various industries. It provides platforms for enterprise resource planning, human resources, finance, logistics, and more, serving large enterprises and SMEs in Brazil and internationally. The company emphasizes innovation, AI, and integrated services, with a strong focus on digital ecosystems and customer support.
image: https://www.totvs.com/imagens/image-share.jpg
layout: provider
modified: '2026-10-13'
name: TOTVS
nav: Providers
network: true
overview: 'TOTVS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, ERP, Cloud, and Brazil.


  TOTVS''s developer surface includes pricing, engineering blog, documentation, support, and 11 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.62
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 38.8
    discoverability: 57.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 14.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/totvs/totvs-2026-11-03T144927.png
security:
- kind: domain-security
  name: TOTVS Domain Security
  slug: totvs-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: totvs
tags:
- Company
- Technology
- ERP
- Cloud
- Brazil
website: https://www.totvs.com
---
