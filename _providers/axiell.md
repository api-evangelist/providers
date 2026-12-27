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
  href: https://artifacts.apis.io/axiell/hosts/axiell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axiell-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://www.axiell.com/support-resources/contact-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.axiell.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.axiell.com/knowledge/blog/
- group: auth
  href: https://artifacts.apis.io/axiell/security/axiell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axiell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axiell.com/
coverage:
  checked: '2026-11-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.axiell.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Axiell provides software solutions for libraries, museums, archives, schools and vital records, helping cultural and knowledge institutions manage collections, improve services and engage audiences. Their products include EMu, Quria, CultureConnect and other digital asset management tools, delivered globally across many regions.
image: https://www.axiell.com/app/uploads/2019/03/axiell-culture-knowledge.jpg
layout: provider
modified: '2026-11-16'
name: Axiell (KE EMu)
nav: Providers
network: true
overview: 'Axiell (KE EMu) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Library, Museums, and Archives.


  Axiell (KE EMu)''s developer surface includes support, engineering blog, and 4 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.05
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axiell/axiell-2026-12-08T193542.png
security:
- kind: domain-security
  name: Axiell (KE EMu) Domain Security
  slug: axiell-domain-security
  summary_line: TLSv1.3 · DMARC
slug: axiell
tags:
- Company
- Software
- Library
- Museums
- Archives
- Education
website: https://axiell.com/
---
