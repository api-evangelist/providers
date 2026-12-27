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
- description: Synthetic health data API providing access to realistic patient trajectories via FHIR resources.
  name: K01 API
  slug: api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://k01.is/security
- group: agent
  href: https://artifacts.apis.io/k01-is/llms/k01-is-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/k01-is-llms.txt
- group: other
  href: https://artifacts.apis.io/k01-is/hosts/k01-is-hosts.yml
  title: ''
  type: Hosts
  url: hosts/k01-is-hosts.yml
- group: other
  href: https://artifacts.apis.io/k01-is/vendors/k01-is-vendors.yml
  title: ''
  type: Vendors
  url: vendors/k01-is-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://k01.is/terms
- group: auth
  title: ''
  type: Security
  url: https://k01.is/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://k01.is/privacy
- group: other
  title: ''
  type: Leadership
  url: https://k01.is/team/benedikt-kolbeinsson
- group: auth
  href: https://artifacts.apis.io/k01-is/security/k01-is-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/k01-is-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/k01-is/security/k01-is-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/k01-is-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://k01.is/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.k01.is
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/K01labs
coverage:
  checked: '2026-11-13'
  detail: GraphQL and MCP endpoints return 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://api.k01.is/graphql
  - status: 401
    url: https://api.k01.is/mcp
  reason: auth-required
  state: gated
created: '2026-11-13'
description: K01 is a synthetic health data research lab that generates private, realistic synthetic patient trajectories, multi‑modal and longitudinal, using privacy‑preserving generative models. Researchers, clinicians and developers can access data they otherwise could not, with differential privacy guarantees and FHIR‑native output.
image: https://k01.is/assets/og-image.jpg
layout: provider
modified: '2026-11-13'
name: K01
nav: Providers
network: true
overview: K01 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Synthetic Data, Health, Research, Privacy, and FHIR.
random_paper: 29
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 15.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/k01-is/k01-is-2026-12-08T222254.png
security:
- kind: domain-security
  name: K01 Domain Security
  slug: k01-is-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: K01 Trust Center
  slug: k01-is-trust-center
  summary_line: GDPR
slug: k01-is
tags:
- Synthetic Data
- Health
- Research
- Privacy
- FHIR
website: https://k01.is/
---
