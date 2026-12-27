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
  href: https://artifacts.apis.io/tevogen-bio/hosts/tevogen-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tevogen-bio-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tevogen.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tevogen.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://ir.tevogen.com/news/default.aspx
- group: auth
  href: https://artifacts.apis.io/tevogen-bio/security/tevogen-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tevogen-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tevogen.com/
- group: other
  title: ''
  type: x-coverage
  url: https://tevogen.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://tevogen.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Tevogen Bio is a healthcare enterprise focused on improving the affordability and accessibility of life‑saving medicines. The company integrates biotechnology, artificial intelligence, and healthcare services to develop off‑the‑shelf cellular immunotherapies, advance precision medicine through data analytics, and create a more efficient healthcare model that reduces medication costs and expands patient access. It operates across three arms: Tevogen Bio, Tevogen.AI, and Tevogen Healthcare Services, aiming to address unmet needs in the biotech and tech sectors.'
image: https://tevogen.com/wp-content/uploads/2026/09/Tevogen-Inc-Feature-Image.png
layout: provider
modified: '2026-12-23'
name: Tevogen Bio
nav: Providers
network: true
overview: Tevogen Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Healthcare, Artificial Intelligence, Pharmaceuticals, and Company.
random_paper: 39
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.68
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tevogen Bio Domain Security
  slug: tevogen-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tevogen-bio
tags:
- Biotechnology
- Healthcare
- Artificial Intelligence
- Pharmaceuticals
- Company
website: https://tevogen.com/
---
