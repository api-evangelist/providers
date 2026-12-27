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
- description: API for LighthouseAI platform (no public spec discovered)
  name: LighthouseAI API
  slug: lighthouseai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lighthouseai/llms/lighthouseai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lighthouseai-llms.txt
- group: other
  href: https://artifacts.apis.io/lighthouseai/hosts/lighthouseai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lighthouseai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lighthouseai/vendors/lighthouseai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lighthouseai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lighthouseai.com/terms
- group: start
  title: ''
  type: Login
  url: https://app.lighthouseai.com/login
- group: auth
  href: https://artifacts.apis.io/lighthouseai/security/lighthouseai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lighthouseai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lighthouseai.com/
coverage:
  checked: '2026-12-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found on any discovered host.
  evidence:
  - status: 0
    url: https://api.lighthouseai.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: LighthouseAI provides state licensing software and services for healthcare and pharmaceutical companies, offering assessments, custom research, accreditation, regulatory filings, inspection preparation, policy development, and fingerprinting training. Their platform helps manufacturers, distributors, repackagers, and 3PLs navigate complex state licensing requirements efficiently.
image: https://cdn.prod.website-files.com/688bf149800ec4f816cfb430/688d47e6cf4ebc19a658778d_a4f51af24bdc077af332c2af22b378fe_Website-Thumb.png
layout: provider
modified: '2026-12-05'
name: LighthouseAI
nav: Providers
network: true
overview: LighthouseAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Licensing, Healthcare, Compliance, and Software.
random_paper: 6
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 12.1
      score: 6.6
      weight: 0.15
    base: 10.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lighthouseai/lighthouseai-2026-12-08T224700.png
security:
- kind: domain-security
  name: LighthouseAI Domain Security
  slug: lighthouseai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lighthouseai
tags:
- Company
- Licensing
- Healthcare
- Compliance
- Software
website: https://www.lighthouseai.com/
---
