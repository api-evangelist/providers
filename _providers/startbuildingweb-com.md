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
  href: https://artifacts.apis.io/startbuildingweb-com/security/startbuildingweb-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/startbuildingweb-com-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/startbuildingweb-com/integrations/startbuildingweb-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/startbuildingweb-com-integration-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://startbuildingweb.com/guides
- group: company
  title: ''
  type: Blog
  url: https://startbuildingweb.com/templates/blog
- group: auth
  href: https://artifacts.apis.io/startbuildingweb-com/security/startbuildingweb-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/startbuildingweb-com-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/startbuildingweb-com/hosts/startbuildingweb-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/startbuildingweb-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/startbuildingweb-com/vendors/startbuildingweb-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/startbuildingweb-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/startbuildingweb-com/security/startbuildingweb-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/startbuildingweb-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://startbuildingweb.com/
coverage:
  checked: '2026-12-19'
  detail: Documentation pages return HTTP 403, indicating access requires authentication.
  evidence:
  - status: 403
    url: https://startbuildingweb.com/guides
  reason: auth-required
  state: gated
created: '2026-11-27'
description: Start Building Web provides an interactive platform showcasing AI‑generated 3D and multimedia projects built with Codex. The site features a gallery of scroll‑driven experiences, such as watchmakers, underwater scenes, and generative art, each rendered in real time. Visitors can explore projects, view source prompts, and experiment with creative tools. The company positions itself as a showcase for AI‑driven creative coding and interactive storytelling, offering a visual portfolio of experimental web experiences.
image: https://startbuildingweb.com/assets/project-gallery/split-share.png
layout: provider
modified: '2026-11-27'
name: Start Building Web
nav: Providers
network: true
overview: 'Start Building Web is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Creative Coding, Interactive Web, 3D Graphics, and Portfolio.


  Start Building Web''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 15.1
      score: 10.3
      weight: 0.15
    base: 8.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.66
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 7.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Start Building Web Domain Security
  slug: startbuildingweb-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Start Building Web Vulnerability Disclosure
  slug: startbuildingweb-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: startbuildingweb-com
tags:
- Artificial Intelligence
- Creative Coding
- Interactive Web
- 3D Graphics
- Portfolio
website: https://startbuildingweb.com/
---
