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
  href: https://artifacts.apis.io/robocore/hosts/robocore-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/robocore-hosts.yml
- group: build
  href: https://artifacts.apis.io/robocore/packages/robocore-packages.yml
  title: ''
  type: SDKs
  url: packages/robocore-packages.yml
- group: build
  href: https://artifacts.apis.io/robocore/packages/robocore-packages.yml
  title: ''
  type: Packages
  url: packages/robocore-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RoboCore
- group: auth
  href: https://artifacts.apis.io/robocore/security/robocore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robocore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.robocore.net
- group: docs
  title: ''
  type: Documentation
  url: https://www.robocore.net/tutoriais
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.robocore.net/privacidade
coverage:
  checked: '2026-12-20'
  detail: Robocore provides robotics kits and tutorials but does not expose a public API.
  evidence:
  - status: 200
    url: https://www.robocore.net/tutoriais
  reason: not-a-software-company
  state: none
created: '2026-12-20'
description: RoboCore Tecnologia Ltda, founded in 2008 in São Paulo, Brazil, designs, manufactures, and sells educational robotics kits, electronic components, and offers events and tutorials to promote robotics and automation learning. The company operates an online store, provides technical support, and engages the community through workshops, competitions, and online resources, aiming to make technology accessible and affordable.
image: https://www.robocore.net/images/opengraph_robocore.png
layout: provider
modified: '2026-12-20'
name: Robocore
nav: Providers
network: true
overview: 'Robocore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Education, Electronics, and Brazil.


  Robocore''s developer surface includes documentation and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 18.4
      score: 7.0
      weight: 0.15
    base: 10.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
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
    regime: Education & Research
    regime_id: education
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Robocore Domain Security
  slug: robocore-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: robocore
tags:
- Company
- Robotics
- Education
- Electronics
- Brazil
website: https://www.robocore.net
---
