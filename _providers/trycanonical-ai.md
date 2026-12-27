---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- description: API access is invite‑only via a waitlist; no public documentation or OpenAPI spec is available.
  name: TryCanonical API
  slug: trycanonical-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/trycanonical-ai/llms/trycanonical-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trycanonical-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/trycanonical-ai/hosts/trycanonical-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trycanonical-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/trycanonical-ai/vendors/trycanonical-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trycanonical-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trycanonical-ai/security/trycanonical-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trycanonical-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trycanonical.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trycanonical.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trycanonical.ai/terms
- group: operate
  title: ''
  type: Contact
  url: https://trycanonical.ai/contact
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract is publicly accessible despite an invite‑only API.
  evidence:
  - status: unreachable
    url: https://api.trycanonical.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Canonical provides a platform to discover and describe long-tail companies and people. Users can search for companies, retrieve verified shortlists, and access data on funding, jobs, and other metrics via the API. The service is invite‑only, requiring users to join a waitlist to gain API access. It aims to surface hard‑to‑find companies and their executives, integrating LinkedIn profiles and offering data delivery options for developers.
image: https://trycanonical.ai/static/og-image.png
layout: provider
modified: '2026-11-27'
name: Canonical
nav: Providers
network: true
overview: Canonical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Search, Companies, and Platform.
random_paper: 14
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Canonical Domain Security
  slug: trycanonical-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: trycanonical-ai
tags:
- Data
- Search
- Companies
- Platform
website: https://trycanonical.ai/
---
