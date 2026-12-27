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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/onodrim/llms/onodrim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onodrim-llms.txt
- group: other
  href: https://artifacts.apis.io/onodrim/hosts/onodrim-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onodrim-hosts.yml
- group: other
  href: https://artifacts.apis.io/onodrim/vendors/onodrim-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onodrim-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.onodrim.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onodrim.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onodrim.com/terms-of-use
- group: company
  title: ''
  type: Careers
  url: https://www.onodrim.com/careers
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.onodrim.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/onodrim/security/onodrim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onodrim-domain-security.yml
coverage:
  checked: '2026-12-23'
  detail: Onodrim's four-page site (home, careers, privacy, terms) and its own llms.txt and AGENTS.md describe a defence and industrial scale-up platform for European producers, with no developer docs, API host or machine-readable contract; contract probes of www.onodrim.com and api.onodrim.com found nothing.
  evidence:
  - status: 200
    url: https://www.onodrim.com
  - status: 200
    url: https://www.onodrim.com/llms.txt
  - status: 200
    url: https://www.onodrim.com/AGENTS.md
  - status: 200
    url: https://www.onodrim.com/sitemap.md
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Onodrim (Onodrim Industries B.V.) is a technology-driven scale-up platform strengthening Europe's defence and industrial foundations. It partners with proven producers and combines technology, operational excellence and industrial expertise to help them scale faster, with teams in Amsterdam, London, Munich, Zurich, Turin, Warsaw, Vilnius and Kyiv. Backed by General Catalyst. It publishes no public API, SDK or developer program.
layout: provider
modified: '2026-12-23'
name: Onodrim
nav: Providers
network: true
overview: Onodrim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defence, Industrial, Manufacturing, and Europe.
random_paper: 0
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.48
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Onodrim Domain Security
  slug: onodrim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onodrim
tags:
- Company
- Defence
- Industrial
- Manufacturing
- Europe
- Scale-Up
website: https://www.onodrim.com
---
