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
- description: API for Botamedi services
  name: Botamedi API
  slug: botamedi-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/botamedi/hosts/botamedi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/botamedi-hosts.yml
- group: auth
  href: https://artifacts.apis.io/botamedi/security/botamedi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/botamedi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thebotamedi.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thebotamedi.com/privacypolicy.html
- group: operate
  title: ''
  type: Support
  url: https://thebotamedi.com/contacts.html
- group: other
  href: https://artifacts.apis.io/botamedi/privacy/botamedi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/botamedi-privacy-policy.yml
coverage:
  checked: '2026-10-03'
  detail: The provider's website returns HTTP 406 for common OpenAPI URLs, and no documentation host is identified.
  evidence:
  - status: 406
    url: https://thebotamedi.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: Botamedi Inc. develops marine phytochemical‑based therapeutics aimed at improving human and animal health. Established in 2001, the company leverages its proprietary SEANOL® technology to create safe, effective treatments derived from marine algae, targeting chronic degenerative diseases and promoting cellular health through natural compounds.
layout: provider
modified: '2026-10-03'
name: Botamedi
nav: Providers
network: true
overview: 'Botamedi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Pharmaceuticals, Marine, Therapeutics, and SEANOL.


  Botamedi''s developer surface includes support and 5 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.32
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/botamedi/botamedi-2026-11-03T122330.png
security:
- kind: domain-security
  name: Botamedi Domain Security
  slug: botamedi-domain-security
  summary_line: TLSv1.3
slug: botamedi
tags:
- Biotechnology
- Pharmaceuticals
- Marine
- Therapeutics
- SEANOL
website: https://thebotamedi.com
---
