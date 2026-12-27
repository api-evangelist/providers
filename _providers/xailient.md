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
  href: https://artifacts.apis.io/xailient/hosts/xailient-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xailient-hosts.yml
- group: other
  href: https://artifacts.apis.io/xailient/vendors/xailient-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xailient-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://xailient.com/news
- group: company
  title: ''
  type: Blog
  url: https://xailient.com/blog/paying-it-forward-how-to-hire-interns/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xailient
- group: auth
  href: https://artifacts.apis.io/xailient/security/xailient-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xailient-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xailient.com/
coverage:
  checked: '2026-12-17'
  detail: The provider's website offers no machine‑readable API specification or documentation.
  evidence:
  - status: 200
    url: https://xailient.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Xailient provides enterprise‑grade, privacy‑safe edge AI solutions that run directly on camera hardware. Their platform enables real‑time object detection, facial recognition and other computer‑vision tasks without streaming video to the cloud, reducing cost and protecting privacy. Serving sectors such as casino gaming, smart home, retail and defense, Xailient offers pre‑integrated smart cameras, edge AI SDKs and fleet‑management tools to help large‑scale deployments comply with global AI and privacy regulations.
layout: provider
modified: '2026-12-17'
name: Xailient
nav: Providers
network: true
overview: 'Xailient is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Edge Computing, Computer Vision, Privacy, and Enterprise.


  Xailient''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.46
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xailient Domain Security
  slug: xailient-domain-security
  summary_line: TLSv1.3
slug: xailient
tags:
- Artificial Intelligence
- Edge Computing
- Computer Vision
- Privacy
- Enterprise
website: https://xailient.com/
---
