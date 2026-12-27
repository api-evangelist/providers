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
  href: https://artifacts.apis.io/riverside-research/hosts/riverside-research-hosts.yml
  title: ''
  type: Hosts
  url: hosts/riverside-research-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.riversideresearch.org/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.riversideresearch.org/who-we-are/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.riversideresearch.org/insights/category/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/riversideresearch
- group: auth
  href: https://artifacts.apis.io/riverside-research/security/riverside-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riverside-research-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.riversideresearch.org
- group: other
  href: https://artifacts.apis.io/riverside-research/privacy/riverside-research-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/riverside-research-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: http://api.riversideresearch.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Riverside Research is a nonprofit research organization focused on advanced technologies such as artificial intelligence, plasma physics, radar systems, and secure communications. It provides expertise and services to government and industry partners, offering AI Forge, collection planning tools, and secure platform solutions. The organization emphasizes innovation, community outreach, and a culture of collaboration, aiming to advance scientific research and technology development.
image: https://www.riversideresearch.org/uploads/_1200x630_crop_center-center_none/SEO-Image.jpg
layout: provider
modified: '2026-10-28'
name: Riverside Research
nav: Providers
network: true
overview: 'Riverside Research is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Research, Artificial Intelligence, Plasma Physics, and Radar Systems.


  Riverside Research''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/riverside-research/riverside-research-2026-11-03T142326.png
security:
- kind: domain-security
  name: Riverside Research Domain Security
  slug: riverside-research-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: riverside-research
tags:
- Non-Profit
- Research
- Artificial Intelligence
- Plasma Physics
- Radar Systems
website: http://www.riversideresearch.org
---
