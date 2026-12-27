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
    consent_identity: signal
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ageospatial/llms/ageospatial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ageospatial-llms.txt
- group: other
  href: https://artifacts.apis.io/ageospatial/hosts/ageospatial-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ageospatial-hosts.yml
- group: other
  href: https://artifacts.apis.io/ageospatial/vendors/ageospatial-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ageospatial-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ageospatial.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ageospatial.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AGEOspatial
- group: auth
  href: https://artifacts.apis.io/ageospatial/security/ageospatial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ageospatial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ageospatial.com/
coverage:
  checked: '2026-12-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at any probed API host.
  evidence:
  - status: 0
    url: https://api.ageospatial.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: 'Ageospatial is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
image: https://www.ageospatial.com/opengraph-image?v=bridge-v3
layout: provider
modified: '2026-12-06'
name: Ageospatial
nav: Providers
network: true
overview: Ageospatial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Geospatial AI, Property Intelligence, Credit Decision, Insurance, and Finance.
random_paper: 2
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 16.6
      score: 11.7
      weight: 0.15
    base: 8.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.93
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ageospatial/ageospatial-2026-12-08T091912.png
security:
- kind: domain-security
  name: Ageospatial Domain Security
  slug: ageospatial-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ageospatial
tags:
- Geospatial AI
- Property Intelligence
- Credit Decision
- Insurance
- Finance
- Satellite Imagery
website: https://ageospatial.com/
---
