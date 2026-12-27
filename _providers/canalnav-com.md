---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/canalnav-com/plans/canalnav-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/canalnav-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/canalnav-com/llms/canalnav-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/canalnav-com-llms.txt
- group: other
  href: https://artifacts.apis.io/canalnav-com/hosts/canalnav-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/canalnav-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/canalnav-com/vendors/canalnav-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/canalnav-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://canalnav.com/terms/
- group: docs
  title: ''
  type: Documentation
  url: https://canalnav.com/guides/
- group: auth
  href: https://artifacts.apis.io/canalnav-com/security/canalnav-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canalnav-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://canalnav.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://canalnav.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://canalnav.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/canalnav-com/terms/canalnav-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/canalnav-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/canalnav-com/privacy/canalnav-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/canalnav-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/canalnav-com/eligibility/canalnav-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/canalnav-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/canalnav-com/ai-preferences/canalnav-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/canalnav-com-ai-preferences.yml
coverage:
  checked: '2026-11-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite public documentation pages.
  evidence:
  - status: 404
    url: https://api.canalnav.com/openapi.json
  - status: 404
    url: https://api.canalnav.com/openapi.yaml
  - status: 404
    url: https://api.canalnav.com/v1/openapi.json
  - status: 404
    url: https://api.canalnav.com/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: Canal Nav is a free route planner and live map for the UK’s canals and rivers, providing boaters with tools to plan cruises, work through locks, and explore waterways. The service offers real‑time navigation, route optimization, and open data integrations to help users enjoy the canal network safely and efficiently.
image: https://canalnav.com/app/uploads/2026/07/canalnav-og.png
layout: provider
modified: '2026-11-04'
name: Canal Nav
nav: Providers
network: true
overview: 'Canal Nav is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Navigation, Boating, UK Canals, Route Planner, and Open Data.


  Canal Nav''s developer surface includes documentation, pricing, and 12 more developer resources.'
plans:
- name: Canal Nav Plans Pricing
  plan_count: 5
  slug: canalnav-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 13.3
      score: 8.5
      weight: 0.15
    base: 20.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.44
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 19.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Canal Nav Domain Security
  slug: canalnav-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: canalnav-com
tags:
- Navigation
- Boating
- UK Canals
- Route Planner
- Open Data
website: https://canalnav.com/
---
