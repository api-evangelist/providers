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
api_count: 1
apis:
- description: IVD framework API providing access to the Intent‑Verified Development platform.
  name: IVD API
  slug: ivd
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/ivdframework-dev/conformance/ivdframework-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ivdframework-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/ivdframework-dev/hosts/ivdframework-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ivdframework-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/ivdframework-dev/vendors/ivdframework-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ivdframework-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ivdframework-dev/security/ivdframework-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ivdframework-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ivdframework.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://ivdframework.dev/docs/positioning.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leocelis/ivd
- group: commercial
  title: ''
  type: TermsOfService
  url: https://github.com/leocelis/ivd/blob/main/TERMS_OF_SERVICE.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://github.com/leocelis/ivd/blob/main/PRIVACY_POLICY.md
coverage:
  checked: '2026-11-12'
  detail: Provider documentation is static HTML with no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts available.
  evidence:
  - status: 200
    url: https://ivdframework.dev/docs/positioning.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: IVD (Intent‑Verified Development) provides an open‑source framework that lets AI agents verify their own outputs before code is generated. By defining intent artifacts with constraints and automated tests, IVD ensures compliance with policies such as the EU AI Act, reduces hallucinations, and integrates with tools like Cursor, Claude, and VS Code. The platform offers 19 core tools for intent creation, validation, discovery, and judgment, plus a suite of compliance utilities, all available free for individuals and self‑hosted or via a hosted server.
layout: provider
modified: '2026-11-12'
name: IVD
nav: Providers
network: true
overview: 'IVD is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Intent Verification, Development Tools, Open Source, and Compliance.


  IVD''s developer surface includes documentation and 8 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 13.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ivdframework-dev/ivdframework-dev-2026-12-08T221441.png
security:
- kind: domain-security
  name: IVD Domain Security
  slug: ivdframework-dev-domain-security
  summary_line: TLSv1.3
slug: ivdframework-dev
tags:
- Artificial Intelligence
- Intent Verification
- Development Tools
- Open Source
- Compliance
website: https://ivdframework.dev/
---
