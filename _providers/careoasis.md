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
- description: API for CareOasis caregiver enrollment and resources
  name: CareOasis API
  slug: careoasis-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/careoasis/llms/careoasis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/careoasis-llms.txt
- group: auth
  href: https://artifacts.apis.io/careoasis/well-known/careoasis-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/careoasis-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/careoasis/well-known/careoasis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/careoasis-well-known.yml
- group: other
  href: https://artifacts.apis.io/careoasis/hosts/careoasis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/careoasis-hosts.yml
- group: other
  href: https://artifacts.apis.io/careoasis/vendors/careoasis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/careoasis-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thecareoasis.com/privacypolicy
- group: start
  title: ''
  type: Login
  url: https://app.thecareoasis.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.thecareoasis.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thecareoasis.com/
- group: auth
  href: https://artifacts.apis.io/careoasis/security/careoasis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/careoasis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thecareoasis.com
coverage:
  checked: '2026-12-13'
  detail: Documentation pages are static HTML with no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.thecareoasis.com/signin
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: CareOasis helps Ohio families get paid to care for their loved ones through Medicaid programs such as PASSPORT, MyCare, and Structured Family Caregiving. The platform provides resources, training, and support for family caregivers, enabling them to receive compensation for their care work. It offers a portal to apply for benefits, access information, and connect with community resources, aiming to improve caregiver financial stability and wellbeing across Ohio.
image: https://www.thecareoasis.com/assets/careoasis-logo.png
layout: provider
modified: '2026-12-13'
name: CareOasis
nav: Providers
network: true
overview: 'CareOasis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Caregiving, Ohio, Medicaid, Family Support, and Healthcare.


  CareOasis'' developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 12.1
      score: 8.6
      weight: 0.15
    base: 14.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.35
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CareOasis Domain Security
  slug: careoasis-domain-security
  summary_line: TLSv1.3 · DMARC
slug: careoasis
tags:
- Caregiving
- Ohio
- Medicaid
- Family Support
- Healthcare
website: https://www.thecareoasis.com
---
