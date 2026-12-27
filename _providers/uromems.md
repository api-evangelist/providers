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
  href: https://artifacts.apis.io/uromems/hosts/uromems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uromems-hosts.yml
- group: other
  href: https://artifacts.apis.io/uromems/vendors/uromems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/uromems-vendors.yml
- group: auth
  href: https://artifacts.apis.io/uromems/security/uromems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uromems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uromems.com/
- group: operate
  title: ''
  type: Support
  url: https://www.uromems.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.uromems.com/press/
- group: company
  title: ''
  type: Careers
  url: https://www.uromems.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uromems.com/legal/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uromems/
- group: other
  title: ''
  type: Venue
  url: https://equityzen.com/company/uromems
coverage:
  checked: '2026-12-24'
  detail: UroMems is a clinical-stage implantable medical device maker (UroActive); www.uromems.com links no developer, API or docs pages, support.uromems.com is an Atera IT-helpdesk customer portal rather than a developer surface, no uromems GitHub org exists, and preflight contract discovery found no OpenAPI, AsyncAPI, GraphQL or MCP surface on www, support or api.uromems.com.
  evidence:
  - status: 200
    url: https://www.uromems.com/
  - status: 200
    url: https://support.uromems.com/
  - status: 404
    url: https://api.github.com/orgs/uromems
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: UroMems is a French medical device company (UroMems SAS, registered in Grenoble, headquartered in Eybens, France, with operations in Minneapolis, Minnesota) developing smart active implantable medical devices. Its first product, UroActive, is an automated, remotely adjustable implant built on its proprietary MyoElectroMechanical Systems (MEMS) technology to treat stress urinary incontinence in women and men; it is an investigational device under clinical study (SOPHIA2) and not yet CE marked. UroMems publishes no public developer API, documentation or developer portal.
image: https://www.uromems.com/wp-content/uploads/2025/07/uromems-implantable-solutions-home.jpg
layout: provider
modified: '2026-12-24'
name: UroMems
nav: Providers
network: true
overview: 'UroMems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Implantable Devices, Urology, and Stress Urinary Incontinence.


  UroMems'' developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 12.1
      score: 6.6
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.1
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
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UroMems Domain Security
  slug: uromems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uromems
tags:
- Company
- Medical Devices
- Implantable Devices
- Urology
- Stress Urinary Incontinence
- Medical Technology
- Healthcare
website: https://www.uromems.com/
---
