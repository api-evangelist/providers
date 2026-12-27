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
  href: https://artifacts.apis.io/jasswiki-ch/llms/jasswiki-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jasswiki-ch-llms.txt
- group: agent
  href: https://artifacts.apis.io/jasswiki-ch/well-known/jasswiki-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jasswiki-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/jasswiki-ch/hosts/jasswiki-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jasswiki-ch-hosts.yml
- group: other
  href: https://artifacts.apis.io/jasswiki-ch/vendors/jasswiki-ch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jasswiki-ch-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://jasswiki.ch/begriffe/grundbegriffe/team/
- group: auth
  href: https://artifacts.apis.io/jasswiki-ch/security/jasswiki-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jasswiki-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jasswiki.ch/
coverage:
  checked: '2026-11-13'
  detail: OpenAPI endpoint https://api.jasswiki.ch/openapi.json returns 401 Unauthorized, indicating no public machine‑readable spec.
  evidence:
  - status: 401
    url: https://api.jasswiki.ch/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: JassWiki is a Swiss initiative by the Jassverband Schweiz providing a comprehensive reference for the traditional Swiss card game Jass. The site offers detailed rules, variants, terminology, history, and strategic guides, along with digital Jass apps and resources. It is supported by the Swiss Federal Office of Culture and serves as an educational and cultural resource for players and enthusiasts.
image: https://jasswiki.ch/og-default.png
layout: provider
modified: '2026-11-12'
name: JassWiki
nav: Providers
network: true
overview: JassWiki is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Swiss, Card Games, Culture, and Education.
random_paper: 37
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 18.4
      score: 4.4
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jasswiki-ch/jasswiki-ch-2026-12-08T221627.png
security:
- kind: domain-security
  name: JassWiki Domain Security
  slug: jasswiki-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: jasswiki-ch
tags:
- Company
- Swiss
- Card Games
- Culture
- Education
website: https://jasswiki.ch/
---
