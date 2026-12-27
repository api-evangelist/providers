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
- group: agent
  href: https://artifacts.apis.io/kyntrax-com/llms/kyntrax-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kyntrax-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kyntrax-com/hosts/kyntrax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kyntrax-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kyntrax-com/vendors/kyntrax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kyntrax-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kyntrax.com/en/terms-of-use-and-intellectual-property/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kyntrax.com/en/privacy-notice/
- group: auth
  href: https://artifacts.apis.io/kyntrax-com/security/kyntrax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kyntrax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kyntrax.com/
coverage:
  checked: '2026-11-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.kyntrax.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Kyntrax provides process‑oriented digital transformation services, focusing on ERP, automation and AI solutions for commercial and industrial businesses. Their approach starts with a detailed assessment of a company’s actual operations, identifying inefficiencies, data‑flow gaps and responsibility issues before implementing ERP, automation or AI technologies. This ensures measurable, controlled digitalisation that drives profitability and operational clarity.
image: https://kyntrax.com/assets/kyntrax-social.jpg
layout: provider
modified: '2026-11-14'
name: Kyntrax
nav: Providers
network: true
overview: Kyntrax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 29
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.05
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
    operational_transparency: 0.0
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kyntrax-com/kyntrax-com-2026-12-08T223708.png
security:
- kind: domain-security
  name: Kyntrax Domain Security
  slug: kyntrax-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kyntrax-com
tags:
- Company
website: https://kyntrax.com/
---
