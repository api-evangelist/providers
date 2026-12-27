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
api_count: 1
apis:
- description: Craftwork does not expose a public developer API; the website provides online quote tools but no machine-readable API.
  name: Craftwork API
  slug: craftwork-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/craftwork/llms/craftwork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/craftwork-llms.txt
- group: agent
  href: https://artifacts.apis.io/craftwork/well-known/craftwork-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/craftwork-well-known.yml
- group: other
  href: https://artifacts.apis.io/craftwork/hosts/craftwork-hosts.yml
  title: ''
  type: Hosts
  url: hosts/craftwork-hosts.yml
- group: other
  href: https://artifacts.apis.io/craftwork/vendors/craftwork-vendors.yml
  title: ''
  type: Vendors
  url: vendors/craftwork-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://craftwork.com/policies/tos
- group: auth
  title: ''
  type: Security
  url: https://craftwork.com/policies/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://craftwork.com/policies/privacy
- group: auth
  href: https://artifacts.apis.io/craftwork/security/craftwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/craftwork-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://craftwork.com/
coverage:
  checked: '2026-12-15'
  detail: Craftwork provides online quote tools but does not offer a public developer API or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://craftwork.com/
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Craftwork is a painting and remodeling company based in Charlotte and Raleigh, North Carolina. They offer interior and exterior painting, cabinet refinishing, and other home improvement services. The business emphasizes professional workmanship, high customer satisfaction, and free estimates. While they maintain a modern website with online quote tools, they do not currently expose a public API for developers.
image: https://craftwork.com/api/og
layout: provider
modified: '2026-12-14'
name: Craftwork
nav: Providers
network: true
overview: Craftwork is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Painting, Home Improvement, Interior Design, and Exterior.
random_paper: 19
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 15.1
      score: 19.9
      weight: 0.15
    base: 11.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Craftwork Domain Security
  slug: craftwork-domain-security
  summary_line: TLSv1.3 · DMARC
slug: craftwork
tags:
- Company
- Painting
- Home Improvement
- Interior Design
- Exterior
website: https://craftwork.com/
---
