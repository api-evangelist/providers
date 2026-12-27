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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: QR code generation and management API
  name: Useqr API
  slug: useqr-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/useqr-co/llms/useqr-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useqr-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/useqr-co/well-known/useqr-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/useqr-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/useqr-co/hosts/useqr-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/useqr-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/useqr-co/vendors/useqr-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/useqr-co-vendors.yml
- group: build
  href: https://artifacts.apis.io/useqr-co/packages/useqr-co-packages.yml
  title: ''
  type: SDKs
  url: packages/useqr-co-packages.yml
- group: build
  href: https://artifacts.apis.io/useqr-co/packages/useqr-co-packages.yml
  title: ''
  type: Packages
  url: packages/useqr-co-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useqr.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://useqr.co/pricing
- group: start
  title: ''
  type: Login
  url: https://useqr.co/login
- group: auth
  href: https://artifacts.apis.io/useqr-co/security/useqr-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useqr-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useqr.co/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found despite API reference page.
  evidence:
  - status: 200
    url: https://useqr.co/api
  - status: 404
    url: https://api.useqr.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Useqr provides a print‑once QR code platform for direct‑to‑consumer packaging. Brands can generate dynamic QR codes that never change, edit the destination URL after printing, and own the landing page with analytics, version rollback, and custom domains. A free tier offers static QR design and three dynamic codes, while Pro unlocks unlimited dynamic codes, destination edits, analytics, and branding features.
image: https://useqr.co/opengraph-image?56432d67231e837a
layout: provider
modified: '2026-11-27'
name: useqr
nav: Providers
network: true
overview: 'useqr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include QR, Dynamic, Packaging, and Software-as-a-Service.


  useqr''s developer surface includes pricing and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 13.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: useqr Domain Security
  slug: useqr-co-domain-security
  summary_line: TLSv1.3 · HSTS
slug: useqr-co
tags:
- QR
- Dynamic
- Packaging
- Software-as-a-Service
website: https://useqr.co/
---
