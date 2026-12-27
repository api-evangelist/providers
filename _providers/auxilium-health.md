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
    mcp_server: documented
    mcp_tool_quality: half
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/auxilium-health/llms/auxilium-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auxilium-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/auxilium-health/mcp/auxilium-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/auxilium-health-mcp.yml
- group: other
  href: https://artifacts.apis.io/auxilium-health/hosts/auxilium-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auxilium-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/auxilium-health/vendors/auxilium-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auxilium-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/auxilium-health/security/auxilium-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auxilium-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.auxiliumhealth.ca
- group: docs
  title: ''
  type: Documentation
  url: https://www.auxiliumhealth.ca/about
- group: operate
  title: ''
  type: Support
  url: https://www.auxiliumhealth.ca/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.auxiliumhealth.ca/privacy-policy
- group: other
  href: https://artifacts.apis.io/auxilium-health/privacy/auxilium-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auxilium-health-privacy-policy.yml
coverage:
  checked: '2026-09-26'
  detail: Docs are rendered via Wix platform, preventing machine‑readable extraction of an API contract.
  evidence:
  - status: 200
    url: https://www.auxiliumhealth.ca/about
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Auxilium Health provides a comprehensive suite of patient support programs and services to streamline access to medical treatments for physicians and patients. Based in Toronto, Canada, the company offers dedicated portal programs, product provision, data insight, and optiCare services, ensuring high-quality, safe, and efficient patient care across the healthcare ecosystem.
image: https://static.wixstatic.com/media/410637_0a2011e0519745a2a2d88844ef9b6dd2%7Emv2.png/v1/fit/w_2500,h_1330,al_c/410637_0a2011e0519745a2a2d88844ef9b6dd2%7Emv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.auxiliumhealth.ca.
  name: Auxilium Health MCP Server
  slug: auxilium-health-mcp-yml
modified: '2026-09-26'
name: Auxilium Health
nav: Providers
network: true
overview: 'Auxilium Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Patient Support, Toronto, Canada, and Services.


  Auxilium Health''s developer surface includes documentation, support, and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 11.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.1
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auxilium-health/auxilium-health-2026-10-11T101021.png
security:
- kind: domain-security
  name: Auxilium Health Domain Security
  slug: auxilium-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: auxilium-health
tags:
- Healthcare
- Patient Support
- Toronto
- Canada
- Services
website: https://www.auxiliumhealth.ca
---
