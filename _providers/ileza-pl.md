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
  href: https://artifacts.apis.io/ileza-pl/well-known/ileza-pl-bahdanhal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ileza-pl-bahdanhal-security.txt
- group: auth
  title: ''
  type: Security
  url: https://bahdanhal.pl/services
- group: agent
  href: https://artifacts.apis.io/ileza-pl/llms/ileza-pl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ileza-pl-llms.txt
- group: auth
  href: https://artifacts.apis.io/ileza-pl/well-known/ileza-pl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ileza-pl-security.txt
- group: agent
  href: https://artifacts.apis.io/ileza-pl/well-known/ileza-pl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ileza-pl-well-known.yml
- group: other
  href: https://artifacts.apis.io/ileza-pl/hosts/ileza-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ileza-pl-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://ileza.pl/blog/
- group: auth
  href: https://artifacts.apis.io/ileza-pl/security/ileza-pl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ileza-pl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ileza-pl/security/ileza-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ileza-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ileza.pl/
- group: docs
  title: ''
  type: APIReference
  url: https://ileza.pl/mcp
coverage:
  checked: '2026-11-12'
  detail: Developer reference pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://ileza.pl/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: IleZa.pl is a Polish price‑comparison service that tracks product prices, price ranges and historical changes for configurations in Poland. It offers a public read‑only MCP server allowing users to retrieve price history without authentication. The site provides tools for users to suggest new products and view market trends, focusing on transparent pricing information for consumers.
image: https://ileza.pl/og-image.png
layout: provider
modified: '2026-11-12'
name: IleZa.pl
nav: Providers
network: true
overview: 'IleZa.pl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Price Comparison, Consumer Finance, Poland, and Open Data.


  IleZa.pl''s developer surface includes engineering blog, API reference, and 9 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 13.3
      score: 13.3
      weight: 0.15
    base: 9.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.0
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 5.8
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ileza-pl/ileza-pl-2026-12-08T220009.png
security:
- kind: domain-security
  name: IleZa.pl Domain Security
  slug: ileza-pl-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: IleZa.pl Vulnerability Disclosure
  slug: ileza-pl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ileza-pl
tags:
- Company
- Price Comparison
- Consumer Finance
- Poland
- Open Data
website: https://ileza.pl/
---
