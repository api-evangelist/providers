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
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.naviam.io/solutions/security
- group: agent
  href: https://artifacts.apis.io/naviam/llms/naviam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/naviam-llms.txt
- group: agent
  href: https://artifacts.apis.io/naviam/well-known/naviam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/naviam-well-known.yml
- group: other
  href: https://artifacts.apis.io/naviam/hosts/naviam-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/naviam-hosts.yml
- group: other
  href: https://artifacts.apis.io/naviam/vendors/naviam-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/naviam-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.naviam.io/company/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.naviam.io/hc/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.naviam.io/solutions/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.naviam.io/company/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.naviam.io/company/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/naviam-io
- group: company
  title: ''
  type: Blog
  url: https://www.naviam.io/resources/blog
- group: auth
  href: https://artifacts.apis.io/naviam/security/naviam-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/naviam-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/naviam/security/naviam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naviam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://naviam.io
coverage:
  checked: '2026-12-23'
  detail: Provider documentation pages exist but no machine-readable API contract was found.
  evidence:
  - status: 200
    url: https://www.naviam.io/company/contact
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Naviam provides IBM Maximo and Enterprise Asset Management (EAM) solutions through its Naviam Cloud+ platform. The company offers a suite of products including mobile operations, planning, data studio, GIS, and industry accelerators for sectors such as energy, utilities, manufacturing, transportation, public sector, facilities management, healthcare, data centers, and telecommunications. Naviam focuses on streamlining asset-intensive organizations’ journeys with cloud‑based, BYOL solutions, robust security, compliance, and integration with IBM Maximo®.
image: https://cdn.prod.website-files.com/670ebd1374c9824dfb074256/67e6f16670e6fc9d26b180ae_3dd9b723b3df078e85aa20da19777299_Naviam-Blog-Open-Graph-Image-Placeholder.png
layout: provider
modified: '2026-12-23'
name: Naviam
nav: Providers
network: true
overview: 'Naviam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Asset Management, IBM Maximo, Cloud Platform, and Enterprise Software.


  Naviam''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 14.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Naviam Domain Security
  slug: naviam-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Naviam Trust Center
  slug: naviam-trust-center
  summary_line: SOC 2, ISO 27001
slug: naviam
tags:
- Company
- Asset Management
- IBM Maximo
- Cloud Platform
- Enterprise Software
website: https://naviam.io
---
