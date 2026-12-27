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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/neodemos-nl/security/neodemos-nl-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/neodemos-nl-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/neodemos-nl/llms/neodemos-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neodemos-nl-llms.txt
- group: auth
  href: https://artifacts.apis.io/neodemos-nl/well-known/neodemos-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neodemos-nl-security.txt
- group: agent
  href: https://artifacts.apis.io/neodemos-nl/well-known/neodemos-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neodemos-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/neodemos-nl/hosts/neodemos-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neodemos-nl-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://neodemos.nl/login
- group: auth
  href: https://artifacts.apis.io/neodemos-nl/security/neodemos-nl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neodemos-nl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neodemos-nl/security/neodemos-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neodemos-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neodemos.nl/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neodemos.nl/privacy
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on api.neodemos.nl despite probing common spec paths.
  evidence:
  - status: 0
    url: https://api.neodemos.nl/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: NeoDemos is a Dutch civic tech initiative that makes municipal council documents searchable and AI‑augmented for Dutch municipalities. It aggregates public council records, provides contextual links, and offers AI‑generated summaries while preserving source citations. The platform aims to increase transparency, reduce manual research time for council staff, and enable citizens, journalists, and researchers to explore legislative history and decisions.
image: https://neodemos.nl/static/og/neodemos.png
layout: provider
modified: '2026-11-19'
name: NeoDemos
nav: Providers
network: true
overview: NeoDemos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Civic Tech, Transparency, Artificial Intelligence, Netherlands, and Government.
random_paper: 1
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.85
      facet: regulatory
      mean: 13.3
      score: 19.0
      weight: 0.15
    base: 11.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NeoDemos Domain Security
  slug: neodemos-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: NeoDemos Vulnerability Disclosure
  slug: neodemos-nl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: neodemos-nl
tags:
- Civic Tech
- Transparency
- Artificial Intelligence
- Netherlands
- Government
website: https://neodemos.nl/
---
