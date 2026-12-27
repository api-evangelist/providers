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
  href: https://artifacts.apis.io/edgecortix/hosts/edgecortix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edgecortix-hosts.yml
- group: other
  href: https://artifacts.apis.io/edgecortix/vendors/edgecortix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edgecortix-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.edgecortix.com/en/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://www.edgecortix.com/_hcms/mem/register?redirect_url=https%3A%2F%2Fwww.edgecortix.com%2Fen%2Fdevelopers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edgecortix.com/en/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.edgecortix.com/en/news
- group: other
  title: ''
  type: Leadership
  url: https://www.edgecortix.com/en/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.edgecortix.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.edgecortix.com/en/video/mera-studio-quick-start
- group: auth
  href: https://artifacts.apis.io/edgecortix/security/edgecortix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgecortix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.edgecortix.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://www.edgecortix.com/en/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.edgecortix.com/en/developers
coverage:
  checked: '2026-12-01'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.edgecortix.com/en/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Edgecortix designs and manufactures energy‑efficient AI processors and acceleration platforms for edge and embedded applications. Their solutions target industries such as aerospace, robotics, smart‑city, and industrial automation, offering low‑power, high‑performance compute for physical AI workloads. The company emphasizes scalable, radiation‑resilient designs and provides development tools, reference hardware, and support for customers integrating AI at the edge.
image: https://www.edgecortix.com/hubfs/Edgecortix-featured-image.png
layout: provider
modified: '2026-11-30'
name: Edgecortix
nav: Providers
network: true
overview: 'Edgecortix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Edge Computing, Semiconductors, and Hardware.


  Edgecortix''s developer surface includes signup flow, engineering blog, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.33
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edgecortix/edgecortix-2026-12-08T203241.png
security:
- kind: domain-security
  name: Edgecortix Domain Security
  slug: edgecortix-domain-security
  summary_line: TLSv1.3 · HSTS
slug: edgecortix
tags:
- Company
- Artificial Intelligence
- Edge Computing
- Semiconductors
- Hardware
website: https://www.edgecortix.com/en/
---
