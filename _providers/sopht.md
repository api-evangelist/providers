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
  href: https://artifacts.apis.io/sopht/llms/sopht-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sopht-llms.txt
- group: auth
  href: https://artifacts.apis.io/sopht/well-known/sopht-doc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sopht-doc-security.txt
- group: agent
  href: https://artifacts.apis.io/sopht/well-known/sopht-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sopht-well-known.yml
- group: other
  href: https://artifacts.apis.io/sopht/hosts/sopht-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sopht-hosts.yml
- group: build
  href: https://artifacts.apis.io/sopht/integrations/sopht-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sopht-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sopht/vendors/sopht-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sopht-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sopht/security/sopht-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sopht-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sopht.com/
- group: company
  title: ''
  type: Blog
  url: https://sopht.com/resources
- group: docs
  title: ''
  type: Documentation
  url: https://doc.sopht.com/
- group: company
  title: ''
  type: Newsroom
  url: https://sopht.com/insights/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sopht.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sopht.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sopht.com/legal
- group: operate
  title: ''
  type: Contact
  url: https://sopht.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sopht/
coverage:
  checked: '2026-11-24'
  detail: Sopht sells a SaaS IT cost/carbon platform that consumes customers' tool APIs through read-only connectors; sopht.com publishes no API, api.sopht.com does not resolve, and doc.sopht.com is a Notion help site with no reference or spec (/openapi.json returns the Notion HTML shell, /llms.txt 404).
  evidence:
  - status: 200
    url: https://doc.sopht.com/openapi.json
  - status: 404
    url: https://doc.sopht.com/llms.txt
  - status: 404
    url: https://sopht.com/pricing
  - status: 200
    url: https://sopht.com/faq
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Sopht is a Paris-based IT efficiency platform that automatically collects IT data across cloud, on-prem, devices, applications and AI, calculates cost and carbon per resource, and turns it into prioritized cost- and carbon-reduction action plans (Green IT, CSRD reporting). It gathers data through read-only connectors into tools such as cloud billing exports, VMware, ServiceNow, Dynatrace and Microsoft 365. No public developer API, OpenAPI or developer portal was found; doc.sopht.com is a Notion-hosted documentation site.
image: https://cdn.prod.website-files.com/6a8ddb1179365966f46b2c94/6abf5ec09e0c3304aaf6a7ad_sopht-platform-desktop%402x.png
layout: provider
modified: '2026-11-24'
name: Sopht
nav: Providers
network: true
overview: 'Sopht is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Green IT, FinOps, Carbon Accounting, and IT Asset Management.


  Sopht''s developer surface includes engineering blog, documentation, and 14 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 15.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.95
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
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sopht Domain Security
  slug: sopht-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sopht
tags:
- Company
- Green IT
- FinOps
- Carbon Accounting
- IT Asset Management
- Sustainability
- CSRD
website: https://sopht.com/
---
