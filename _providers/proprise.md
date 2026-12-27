---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/proprise/llms/proprise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proprise-llms.txt
- group: other
  href: https://artifacts.apis.io/proprise/hosts/proprise-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proprise-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://www.proprise.ai/primer/security
- group: auth
  href: https://artifacts.apis.io/proprise/security/proprise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proprise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.proprise.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.proprise.ai/primer/resources/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proprise.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.proprise.ai/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/proprise
- group: other
  title: ''
  type: Subprocessors
  url: https://www.proprise.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.proprise.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.proprise.ai/privacy
coverage:
  checked: '2026-12-23'
  detail: PropRise sells Primer and Beacon as demo-led SaaS; its own llms.txt and site map list only product, guide, glossary and sales pages, with no API, developer docs or contract, and api.proprise.ai does not resolve.
  evidence:
  - status: 200
    url: https://www.proprise.ai/llms.txt
  - status: 200
    url: https://www.proprise.ai/sitemap.xml
  - status: 200
    url: https://www.proprise.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: PropRise builds AI software for commercial real estate teams. Primer is an AI underwriting platform that turns deal-room documents (offering memorandums, rent rolls, T12s) into populated underwriting models for multifamily and self-storage acquisitions, and Beacon is an AI deal-sourcing platform that turns a self-storage developer's buy box into ranked development hotspots, listings, parcels and by-right zoning screens. Backed by Y Combinator, General Catalyst and MetaProp. PropRise does not publish a public API or developer program; both products are sold through demos.
image: https://www.proprise.ai/images/logos/color-proprise-logo.png
layout: provider
modified: '2026-12-23'
name: PropRise
nav: Providers
network: true
overview: 'PropRise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commercial Real Estate, Artificial Intelligence, Underwriting, and Self Storage.


  PropRise''s developer surface includes documentation and 11 more developer resources.'
plans:
- name: PropRise Plans Pricing
  plan_count: 0
  slug: proprise-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 16.6
      score: 21.3
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PropRise Domain Security
  slug: proprise-domain-security
  summary_line: TLSv1.3 · DMARC
slug: proprise
tags:
- Company
- Commercial Real Estate
- Artificial Intelligence
- Underwriting
- Self Storage
- Multifamily
- PropTech
website: https://www.proprise.ai/
---
