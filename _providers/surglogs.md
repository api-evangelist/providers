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
- description: Regulatory compliance platform offering solutions for environment of care, inventory, safety, staff licensure, and policy management.
  name: Surglogs API
  slug: surglogs-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/surglogs/llms/surglogs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/surglogs-llms.txt
- group: auth
  href: https://artifacts.apis.io/surglogs/well-known/surglogs-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/surglogs-help-security.txt
- group: agent
  href: https://artifacts.apis.io/surglogs/well-known/surglogs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/surglogs-well-known.yml
- group: other
  href: https://artifacts.apis.io/surglogs/hosts/surglogs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/surglogs-hosts.yml
- group: other
  href: https://artifacts.apis.io/surglogs/vendors/surglogs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/surglogs-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.surglogs.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blog.surglogs.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://blog.surglogs.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.surglogs.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/surglogs
- group: auth
  href: https://artifacts.apis.io/surglogs/security/surglogs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surglogs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://surglogs.com
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found on the provider's website or docs.
  evidence:
  - status: 404
    url: https://surglogs.com/openapi.json
  - status: 404
    url: https://surglogs.com/openapi.yaml
  - status: 404
    url: https://surglogs.com/swagger.json
  - status: 308
    url: https://surglogs.com/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Surglogs provides a digital platform that enables healthcare facilities to maintain health and safety compliance standards, stay survey‑ready, and streamline regulatory reporting. The solution offers tools for audit preparation, incident tracking, and continuous quality improvement, helping organizations meet industry regulations and improve patient safety outcomes across hospitals and clinics.
image: https://surglogs.com/opengraph-image.png?opengraph-image.02mf0kriioz0d.png
layout: provider
modified: '2026-12-17'
name: Surglogs
nav: Providers
network: true
overview: 'Surglogs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Compliance, Software-as-a-Service, and Regulatory.


  Surglogs'' developer surface includes support, engineering blog, documentation, and 9 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 12.1
      score: 11.0
      weight: 0.15
    base: 14.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Surglogs Domain Security
  slug: surglogs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: surglogs
tags:
- Company
- Healthcare
- Compliance
- Software-as-a-Service
- Regulatory
website: https://surglogs.com
---
