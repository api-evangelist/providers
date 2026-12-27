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
api_count: 1
apis:
- description: The MUI developer documentation provides guides and reference for using the MUI component library, but no public machine‑readable API contract was found.
  name: MUI API
  slug: mui-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mui/plans/mui-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mui-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mui/well-known/mui-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mui-well-known.yml
- group: other
  href: https://artifacts.apis.io/mui/hosts/mui-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mui-hosts.yml
- group: other
  href: https://artifacts.apis.io/mui/vendors/mui-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mui-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.mui.com/hc/en-us
- group: operate
  title: ''
  type: Roadmap
  url: https://mui.com/material-ui/discover-more/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mui.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://mui.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mui
- group: docs
  title: ''
  type: Documentation
  url: https://mui.com/x/guides/telemetry/
- group: company
  title: ''
  type: Blog
  url: https://mui.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://mui.com/material-ui/getting-started/
- group: auth
  href: https://artifacts.apis.io/mui/security/mui-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mui-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mui.com
coverage:
  checked: '2026-12-16'
  detail: Documentation pages exist but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://mui.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: MUI (formerly Material-UI) is an open-source React component library that implements Google's Material Design. It provides a comprehensive suite of free UI tools, including foundational components, advanced X components, design kits, and templates, helping developers build accessible, customizable, and production‑ready user interfaces quickly. The company behind MUI offers extensive documentation, pricing plans, and community support, serving millions of weekly downloads and a large contributor base.
image: https://mui.com/static/social-previews/home-preview.jpg
layout: provider
modified: '2026-12-16'
name: MUI
nav: Providers
network: true
overview: 'MUI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include UI, React, Component Library, Material Design, and Open Source.


  MUI''s developer surface includes support, pricing, documentation, engineering blog, getting-started guide, and 9 more developer resources.'
plans:
- name: MUI Plans Pricing
  plan_count: 4
  slug: mui-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 18.4
      score: 14.8
      weight: 0.15
    base: 21.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.51
  coverage:
    artifact_dirs: 7
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MUI Domain Security
  slug: mui-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mui
tags:
- UI
- React
- Component Library
- Material Design
- Open Source
website: https://mui.com
---
