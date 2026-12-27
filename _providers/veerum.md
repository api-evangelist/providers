---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/veerum/plans/veerum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veerum-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/veerum/conformance/veerum-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veerum-conformance.yml
- group: agent
  href: https://artifacts.apis.io/veerum/well-known/veerum-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veerum-well-known.yml
- group: other
  href: https://artifacts.apis.io/veerum/hosts/veerum-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/veerum-hosts.yml
- group: build
  href: https://artifacts.apis.io/veerum/integrations/veerum-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/veerum-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/veerum/vendors/veerum-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/veerum-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Veerum
- group: auth
  href: https://artifacts.apis.io/veerum/security/veerum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veerum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veerum.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://veerum.com/visops/subscription-plans/
- group: operate
  title: ''
  type: Support
  url: https://veerum.com/support/
- group: company
  title: ''
  type: Blog
  url: https://veerum.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veerum.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://veerum.com/trust-centre/
- group: operate
  title: ''
  type: Contact
  url: https://veerum.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/veerum/
- group: other
  title: ''
  type: X
  url: https://x.com/VEERUMInc/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCx6DbAvIWz9GoaI3jQbZ5dA
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/veerum
created: '2026-12-24'
description: 'VEERUM is a visual 3D operations and asset management company serving heavy industry. Its VisOps (Visual Operations) platform, along with its DigitalTWIN and 3DVAULT products, lets teams visualize and collaborate on physical assets in 3D without going to site: unifying visual industrial data sets, supporting asset register integrity, real-time collaboration and remote site visits for oil and gas, mining, industrial construction, and electric, gas and water utilities. VisOps is sold through tiered subscription plans; the Pro+ tier advertises integration with custom APIs, but VEERUM does not publish public API documentation.'
image: https://veerum.com/wp-content/uploads/2024/09/Veerum-OG-image.jpg
layout: provider
modified: '2026-12-24'
name: VEERUM
nav: Providers
network: true
overview: 'VEERUM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Twin, 3D Visualization, Asset Management, and Visual Operations.


  VEERUM''s developer surface includes pricing, support, engineering blog, YouTube channel, and 15 more developer resources.'
plans:
- name: VEERUM Plans Pricing
  plan_count: 4
  slug: veerum-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.05
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VEERUM Domain Security
  slug: veerum-domain-security
  summary_line: TLSv1.3 · DMARC
slug: veerum
tags:
- Company
- Digital Twin
- 3D Visualization
- Asset Management
- Visual Operations
- Industrial
- Reality Capture
website: https://veerum.com/
---
