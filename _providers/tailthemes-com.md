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
api_count: 1
apis:
- description: API for TailThemes themes and guides as documented
  name: TailThemes API
  slug: tailthemes-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tailthemes-com/llms/tailthemes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tailthemes-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tailthemes-com/hosts/tailthemes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tailthemes-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tailthemes-com/vendors/tailthemes-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tailthemes-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/tailthemes-com/packages/tailthemes-com-packages.yml
  title: ''
  type: SDKs
  url: packages/tailthemes-com-packages.yml
- group: build
  href: https://artifacts.apis.io/tailthemes-com/packages/tailthemes-com-packages.yml
  title: ''
  type: Packages
  url: packages/tailthemes-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tailthemes.com/terms
- group: operate
  title: ''
  type: Support
  url: https://tailthemes.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tailthemes.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://tailthemes.com/guides
- group: company
  title: ''
  type: Blog
  url: https://tailthemes.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tailthemes
- group: auth
  href: https://artifacts.apis.io/tailthemes-com/security/tailthemes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tailthemes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tailthemes.com/
coverage:
  detail: Guides page returns HTML shell with no machine‑readable spec, and no OpenAPI/GraphQL found.
  evidence:
  - status: 200
    url: https://tailthemes.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: TailThemes provides a curated catalog of Tailwind CSS and React templates, offering both free and paid themes, design token systems, and a design skills library. The platform relaunched in 2026 with a new collection of 26 themes, including WordPress themes and comprehensive source code packages. Users can purchase an all‑access license for $79 (until Dec 1 2026) to obtain all themes and courses, with a later price of $129. The site also offers documentation, guides, and a blog covering design and development topics.
image: https://tailthemes.com/opengraph-image?39b4582fcf7ffa3d
layout: provider
modified: '2026-11-26'
name: TailThemes
nav: Providers
network: true
overview: 'TailThemes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tailwind, Themes, Templates, React, and Design.


  TailThemes'' developer surface includes support, documentation, engineering blog, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 14.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TailThemes Domain Security
  slug: tailthemes-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tailthemes-com
tags:
- Tailwind
- Themes
- Templates
- React
- Design
website: https://tailthemes.com/
---
