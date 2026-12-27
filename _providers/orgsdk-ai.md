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
  href: https://artifacts.apis.io/orgsdk-ai/hosts/orgsdk-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orgsdk-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/orgsdk-ai/vendors/orgsdk-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orgsdk-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/orgsdk-ai/packages/orgsdk-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/orgsdk-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/orgsdk-ai/packages/orgsdk-ai-packages.yml
  title: ''
  type: Packages
  url: packages/orgsdk-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orgsdk.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orgsdk.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/OrgSDK/OrgSDK/blob/v0.1.0/docs/npm-distribution.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/OrgSDK/OrgSDK/releases/tag/v0.1.0
- group: auth
  href: https://artifacts.apis.io/orgsdk-ai/security/orgsdk-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orgsdk-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orgsdk.ai/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found at the provider's API host.
  evidence:
  - status: 0
    url: https://api.orgsdk.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: OrgSDK provides a local platform for AI agents to run, persist, and schedule workflows. It offers plugins for GitHub, Google Sheets, and Gmail, enabling reusable actions and run history inspection. Users can install via npm, run on Linux with Node.js, and manage projects through a web UI. The platform emphasizes local execution, privacy, and extensibility for AI-driven automation.
image: https://orgsdk.ai/brand/wordbrand.webp?v=20261023
layout: provider
modified: '2026-11-20'
name: OrgSDK
nav: Providers
network: true
overview: 'OrgSDK is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Local, Open Source, and Automation.


  OrgSDK''s developer surface includes documentation, changelog, and 8 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.11
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OrgSDK Domain Security
  slug: orgsdk-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: orgsdk-ai
tags:
- Artificial Intelligence
- Platform
- Local
- Open Source
- Automation
website: https://orgsdk.ai/
---
