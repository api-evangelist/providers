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
- group: other
  href: https://artifacts.apis.io/luminopia/hosts/luminopia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/luminopia-hosts.yml
- group: other
  href: https://artifacts.apis.io/luminopia/vendors/luminopia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/luminopia-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.luminopia.com/privacy.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/luminopia
- group: auth
  href: https://artifacts.apis.io/luminopia/security/luminopia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luminopia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.luminopia.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://hcp.luminopia.com/mcp
  - status: 200
    url: https://www.luminopia.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Luminopia develops VR-based digital therapeutics for neuro‑visual disorders such as amblyopia (lazy eye). The company creates software that delivers therapeutic visual stimuli through a virtual‑reality headset, targeting the brain to treat vision loss caused by neural deficits. Their FDA‑cleared amblyopia treatment demonstrates a new class of medicines, and they are expanding the platform to other conditions. Luminopia partners with healthcare providers, insurers, and content creators to broaden access and support pediatric patients worldwide.
image: https://cdn.prod.website-files.com/65650d46320d701ba6ed16eb/66448015ac0153d4eed16d8d_Social%20Share%20Logo%201.91_1%20(1).png
layout: provider
modified: '2026-12-15'
name: Luminopia
nav: Providers
network: true
overview: Luminopia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Digital Therapeutics, Vision, and Virtual Reality.
random_paper: 14
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 12.1
      score: 5.2
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.11
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 6.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Luminopia Domain Security
  slug: luminopia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: luminopia
tags:
- Company
- Health Tech
- Digital Therapeutics
- Vision
- Virtual Reality
website: https://www.luminopia.com/
---
