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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/sprintray/llms/sprintray-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sprintray-llms.txt
- group: agent
  href: https://artifacts.apis.io/sprintray/well-known/sprintray-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sprintray-well-known.yml
- group: other
  href: https://artifacts.apis.io/sprintray/hosts/sprintray-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sprintray-hosts.yml
- group: other
  href: https://artifacts.apis.io/sprintray/vendors/sprintray-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sprintray-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sprintray.com/terms-of-service/
- group: start
  title: ''
  type: Login
  url: https://careers.sprintray.com/connect/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://sprintray.com/desktop-software/release-notes/
- group: auth
  href: https://artifacts.apis.io/sprintray/security/sprintray-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sprintray-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sprintray.com
- group: company
  title: ''
  type: Blog
  url: https://sprintray.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://sprintray.com/digital-dentistry/
- group: operate
  title: ''
  type: Support
  url: https://sprintray.com/customer-service-concierge
- group: docs
  title: ''
  type: APIReference
  url: https://sprintray.com/digital-dentistry/
- group: start
  title: ''
  type: GettingStarted
  url: https://sprintray.com/digital-dentistry/
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.sprintray.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: SprintRay Inc. provides 3D printing solutions tailored for digital dentistry, offering a range of dental 3D printers, materials, and cloud-based workflow software. Their platform enables dental professionals to design, print, and post‑process crowns, surgical guides, night guards, aligners, and other dental appliances with FDA‑cleared materials. SprintRay also offers educational resources through SprintRay University and supports customers via a help center and global distribution network.
layout: provider
modified: '2026-12-17'
name: SprintRay
nav: Providers
network: true
overview: 'SprintRay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Printing, Digital Dentistry, Dental Devices, and Healthcare.


  SprintRay''s developer surface includes changelog, engineering blog, documentation, support, API reference, getting-started guide, and 8 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 12.1
      score: 11.9
      weight: 0.15
    base: 18.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.88
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SprintRay Domain Security
  slug: sprintray-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sprintray
tags:
- Company
- 3D Printing
- Digital Dentistry
- Dental Devices
- Healthcare
website: https://sprintray.com
---
