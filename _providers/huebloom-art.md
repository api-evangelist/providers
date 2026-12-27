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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/huebloom-art/llms/huebloom-art-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/huebloom-art-llms.txt
- group: other
  href: https://artifacts.apis.io/huebloom-art/hosts/huebloom-art-hosts.yml
  title: ''
  type: Hosts
  url: hosts/huebloom-art-hosts.yml
- group: other
  href: https://artifacts.apis.io/huebloom-art/vendors/huebloom-art-vendors.yml
  title: ''
  type: Vendors
  url: vendors/huebloom-art-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://huebloom.art/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://huebloom.art/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://huebloom.art/blog/guides
- group: company
  title: ''
  type: Blog
  url: https://huebloom.art/blog
- group: auth
  href: https://artifacts.apis.io/huebloom-art/security/huebloom-art-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huebloom-art-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://huebloom.art/
coverage:
  checked: '2026-11-12'
  detail: The provider's website offers documentation pages but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract is published.
  evidence:
  - status: 200
    url: https://huebloom.art/blog/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Huebloom provides a free collection of printable coloring pages in PDF format for kids and adults. Users can browse a wide variety of categories including animals, holidays, characters, and video games, preview each page and print at home without any signup or registration. The site aims to offer easy access to creative activities and educational resources, supporting families, educators, and hobbyists with high-quality, ready-to-use coloring sheets.
image: https://huebloom.art/brand/huebloom-social-card-1200x630.png
layout: provider
modified: '2026-11-11'
name: Huebloom
nav: Providers
network: true
overview: 'Huebloom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coloring, PDF, Kids, and Adults.


  Huebloom''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.3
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
screenshot: https://apis.io/screenshots/huebloom-art/huebloom-art-2026-12-08T215335.png
security:
- kind: domain-security
  name: Huebloom Domain Security
  slug: huebloom-art-domain-security
  summary_line: TLSv1.3
slug: huebloom-art
tags:
- Company
- Coloring
- PDF
- Kids
- Adults
website: https://huebloom.art/
---
