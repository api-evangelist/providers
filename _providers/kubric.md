---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/kubric/plans/kubric-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kubric-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/kubric/hosts/kubric-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kubric-hosts.yml
- group: other
  href: https://artifacts.apis.io/kubric/vendors/kubric-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kubric-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://kubric.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kubric.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kubric.io/pricing
- group: other
  title: ''
  type: Leadership
  url: https://kubric.io/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cirbuk
- group: auth
  href: https://artifacts.apis.io/kubric/security/kubric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kubric-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.kubric.io
coverage:
  checked: '2026-12-20'
  detail: The provider's homepage returns a JavaScript shell requiring rendering to access documentation.
  evidence:
  - status: 200
    url: https://kubric.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-20'
description: Kubric is a technology company that provides a platform for creating, managing, and scaling 3D content and visualizations. Their services enable developers and designers to integrate high‑quality 3D assets into web, mobile, and VR/AR applications, offering tools for asset management, rendering, and real‑time collaboration. Kubric focuses on simplifying complex 3D workflows, supporting various file formats, and delivering performant APIs for content delivery and manipulation.
image: https://res.cloudinary.com/dsvdhggfk/image/upload/v1584378011/kubric-for-design-teams_vv_hgnhqr.png
layout: provider
modified: '2026-12-20'
name: Kubric
nav: Providers
network: true
overview: 'Kubric is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Design Workspace, Collaboration, Version Control, and Feedback and Approvals.


  Kubric''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: Kubric Plans Pricing
  plan_count: 4
  slug: kubric-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 14.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kubric Domain Security
  slug: kubric-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kubric
tags:
- Design Workspace
- Collaboration
- Version Control
- Feedback and Approvals
website: http://www.kubric.io
---
