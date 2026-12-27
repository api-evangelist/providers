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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://flexscanmd.com/security/
- group: agent
  href: https://artifacts.apis.io/flexscanmd/llms/flexscanmd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flexscanmd-llms.txt
- group: agent
  href: https://artifacts.apis.io/flexscanmd/well-known/flexscanmd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flexscanmd-well-known.yml
- group: other
  href: https://artifacts.apis.io/flexscanmd/hosts/flexscanmd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flexscanmd-hosts.yml
- group: other
  href: https://artifacts.apis.io/flexscanmd/vendors/flexscanmd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flexscanmd-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://flexscanmd.com/features/security/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.flexscanmd.com/
- group: auth
  href: https://artifacts.apis.io/flexscanmd/security/flexscanmd-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flexscanmd-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flexscanmd/security/flexscanmd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexscanmd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flexscanmd.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://flexscanmd.com/request-demo/
- group: company
  title: ''
  type: Blog
  url: https://flexscanmd.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flexscanmd.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flexscanmd.com/privacy-policy/
coverage:
  checked: '2026-11-15'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered despite probing known endpoints and documentation pages.
  evidence:
  - status: 404
    url: https://api.flexscanmd.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: FlexScanMD provides cloud‑based medical inventory management software for clinics, hospitals, and specialty practices. The platform enables real‑time tracking of supplies, medications, and equipment across multiple locations, offering barcode scanning, point‑of‑sale, alerts, reporting, and compliance with HIPAA, HITECH, and DSCSA. It supports integrations with major EMR systems such as Epic, Athenahealth, and Netsuite, and includes a mobile app for on‑the‑go inventory access. FlexScanMD aims to improve workflow efficiency, reduce waste, and enhance patient safety for a wide range of medical specialties.
image: https://flexscanmd.com/wp-content/uploads/2023/05/FlexScanMD-Logo.png
layout: provider
modified: '2026-11-15'
name: FlexScanMD
nav: Providers
network: true
overview: 'FlexScanMD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Inventory, Medical Software, Cloud‑based, and Compliance.


  FlexScanMD''s developer surface includes documentation, getting-started guide, engineering blog, and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 12.1
      score: 13.0
      weight: 0.15
    base: 13.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 46.4
    operational_transparency: 16.7
  previous_composite: 14.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flexscanmd/flexscanmd-2026-12-08T205909.png
security:
- kind: domain-security
  name: FlexScanMD Domain Security
  slug: flexscanmd-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: FlexScanMD Trust Center
  slug: flexscanmd-trust-center
  summary_line: SOC 2, HIPAA
slug: flexscanmd
tags:
- Inventory
- Medical Software
- Cloud‑based
- Compliance
website: https://flexscanmd.com/
---
