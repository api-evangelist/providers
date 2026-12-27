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
  href: https://artifacts.apis.io/revel-io/hosts/revel-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/revel-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/revel-io/integrations/revel-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/revel-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/revel-io/vendors/revel-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/revel-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/revel-io/security/revel-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revel-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revel.io
- group: company
  title: ''
  type: Newsroom
  url: https://www.revel.io/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revel.io/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.revel.io/demo-request
- group: company
  title: ''
  type: Careers
  url: https://www.revel.io/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/revelsoftware/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Revel
- group: other
  title: ''
  type: X
  url: https://x.com/RevelHQ
coverage:
  checked: '2026-12-23'
  detail: Revel's own newsroom says its on-premises platform exposes HTTP/REST APIs for live and logged telemetry plus a Python driver SDK, but there is no public docs host, API reference or contract -- the product ships inside customer deployments (including air-gapped ones) reached only through a demo request.
  evidence:
  - status: 200
    url: https://www.revel.io/newsroom/using-ai-to-build-faster-with-revel
  - status: 200
    url: https://www.revel.io/hardware-integration
  - status: 404
    url: https://www.revel.io/docs
  - status: 404
    url: https://www.revel.io/llms.txt
  - status: 200
    url: https://www.revel.io/demo-request
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: Revel provides a software platform that enables engineers to develop, deploy, and command hardware systems. The platform includes a browser‑based console, a hardware‑control programming language (RevelCode), automated hardware integration, and tools for designing and running tests. It is used by organizations in aerospace, energy, and defense to accelerate development and operate large‑scale industrial hardware.
image: https://cdn.prod.website-files.com/69de32a6bbeee4d0d03c393f/6a454ba18c50e3f3ba5a8257_webimg.png
layout: provider
modified: '2026-12-23'
name: Revel
nav: Providers
network: true
overview: 'Revel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hardware Integration, Industrial Control, Hardware Testing, Aerospace, and Energy.


  Revel''s developer surface includes YouTube channel and 11 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.61
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Revel Domain Security
  slug: revel-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revel-io
tags:
- Hardware Integration
- Industrial Control
- Hardware Testing
- Aerospace
- Energy
- Defense
- Software Platform
website: https://revel.io
---
