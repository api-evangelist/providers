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
- description: Maya Labs does not expose a public API surface.
  name: Maya Labs API
  slug: maya-labs-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/maya-labs/hosts/maya-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/maya-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/maya-labs/vendors/maya-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/maya-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/maya-labs/packages/maya-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/maya-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/maya-labs/packages/maya-labs-packages.yml
  title: ''
  type: Packages
  url: packages/maya-labs-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://blog.mayalabs.io/tag/releases/
- group: auth
  href: https://artifacts.apis.io/maya-labs/security/maya-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maya-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mayalabs.io
- group: company
  title: ''
  type: Blog
  url: https://blog.mayalabs.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mayalabs.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mayalabs.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mayalabsio
created: '2026-12-21'
description: Maya Labs is an applied research lab focused on building self-programming machines and autonomous systems that can write, deploy, and modify custom, interpretable software. Their mission is to create machines that learn efficiently like humans, enabling flexible program synthesis for tasks across media, robotics, and AI. The lab develops technologies such as the PAC-1 program synthesis engine and offers research, benchmarks, and open-source tools to advance general machine intelligence.
image: https://mayalabs.io/images/thumbnail.png
layout: provider
modified: '2026-12-21'
name: Maya Labs
nav: Providers
network: true
overview: 'Maya Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Research, Autonomous Systems, and Program Synthesis.


  Maya Labs'' developer surface includes changelog, engineering blog, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 19.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Maya Labs Domain Security
  slug: maya-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: maya-labs
tags:
- Company
- Artificial Intelligence
- Research
- Autonomous Systems
- Program Synthesis
website: https://mayalabs.io
---
