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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/bear/conformance/bear-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bear-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bear/llms/bear-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bear-llms.txt
- group: agent
  href: https://artifacts.apis.io/bear/well-known/bear-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bear-well-known.yml
- group: other
  href: https://artifacts.apis.io/bear/hosts/bear-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bear-hosts.yml
- group: other
  href: https://artifacts.apis.io/bear/vendors/bear-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bear-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.bear.inc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bear.inc/privacy/
- group: auth
  href: https://artifacts.apis.io/bear/security/bear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bear-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bear.inc/
coverage:
  checked: '2026-12-10'
  detail: Provider docs are public markdown but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://bear.inc/en/services/getting-started/index.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Bear provides an AI‑native accounting service that lets users submit receipts and questions via messaging, keeping their books up‑to‑date daily. The platform automates bookkeeping, offers real‑time financial insights, and supports multilingual interaction, targeting small businesses seeking streamlined finance management.
image: https://bear.inc/assets/og.jpg
layout: provider
modified: '2026-12-10'
name: Bear
nav: Providers
network: true
overview: Bear is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Artificial Intelligence, Finance, and Automation.
random_paper: 10
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 11.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bear Domain Security
  slug: bear-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bear
tags:
- Company
- Accounting
- Artificial Intelligence
- Finance
- Automation
- Small Business
website: https://bear.inc/
---
