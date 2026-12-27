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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/dawnaerospace/llms/dawnaerospace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dawnaerospace-llms.txt
- group: other
  href: https://artifacts.apis.io/dawnaerospace/hosts/dawnaerospace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dawnaerospace-hosts.yml
- group: other
  href: https://artifacts.apis.io/dawnaerospace/vendors/dawnaerospace-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dawnaerospace-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dawnaerospace/security/dawnaerospace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dawnaerospace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dawnaerospace.com
- group: company
  title: ''
  type: Blog
  url: https://www.dawnaerospace.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dawnaerospace.com/legal#terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dawnaerospace.com/legal#privacy
- group: operate
  title: ''
  type: Support
  url: https://www.dawnaerospace.com/contact
- group: commercial
  href: https://artifacts.apis.io/dawnaerospace/terms/dawnaerospace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dawnaerospace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dawnaerospace/privacy/dawnaerospace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dawnaerospace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dawnaerospace/eligibility/dawnaerospace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dawnaerospace-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dawnaerospace/ai-preferences/dawnaerospace-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dawnaerospace-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dawnaerospace/data-license/dawnaerospace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dawnaerospace-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.dawnaerospace.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-22'
description: Dawn Aerospace builds a sustainable, scalable space transportation network, offering reusable spaceplanes and non‑toxic, refuelable in‑space propulsion systems. The company delivers turn‑key propulsion for satellites and operates the Aurora sub‑orbital spaceplane, aiming for routine, affordable access to space with aircraft‑like simplicity. Their mission is to connect Earth and space economies, supporting payloads up to 15 kg to altitudes over 100 km and enabling in‑orbit refueling by 2028.
image: https://static.wixstatic.com/media/cfd301_f5703fabea834e188460d4fa550fd6ed~mv2.jpg/v1/fill/w_2500,h_1406,al_c/cfd301_f5703fabea834e188460d4fa550fd6ed~mv2.jpg
layout: provider
modified: '2026-10-22'
name: Dawnaerospace
nav: Providers
network: true
overview: 'Dawnaerospace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Aerospace, Propulsion, and Satellite.


  Dawnaerospace''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.84
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dawnaerospace/dawnaerospace-2026-11-03T130328.png
security:
- kind: domain-security
  name: Dawnaerospace Domain Security
  slug: dawnaerospace-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dawnaerospace
tags:
- Company
- Space
- Aerospace
- Propulsion
- Satellite
website: https://www.dawnaerospace.com
---
