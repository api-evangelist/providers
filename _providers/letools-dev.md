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
  href: https://artifacts.apis.io/letools-dev/hosts/letools-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/letools-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/letools-dev/vendors/letools-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/letools-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/letools-dev/packages/letools-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/letools-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/letools-dev/packages/letools-dev-packages.yml
  title: ''
  type: Packages
  url: packages/letools-dev-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nolindnaidoo
- group: auth
  href: https://artifacts.apis.io/letools-dev/security/letools-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/letools-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://letools.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://letools.dev/#install
coverage:
  detail: API host https://api.letools.dev returned 404 for standard OpenAPI discovery paths, and no documentation host is known.
  evidence:
  - status: 404
    url: https://api.letools.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Colors-LE provides a suite of seventeen free, single-purpose developer tools designed to extract, validate, and protect data before it reaches AI models. The tools cover strings, numbers, paths, units, identifiers, IP addresses, environment keys, regular expressions, secrets, colors, URLs, dates, dependency versions, translations, Unicode, and even the questions sent to decision models. Available as VS Code extensions, command‑line utilities, and integrations for AI agents, they run locally by default and are released under the MIT license, helping developers ensure data quality and privacy in their workflows.
image: https://letools.dev/opengraph-image?aa8925e4120707e3
layout: provider
modified: '2026-12-24'
name: Colors-LE
nav: Providers
network: true
overview: 'Colors-LE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Data Validation, AI Safety, and Open Source.


  Colors-LE''s developer surface includes getting-started guide and 7 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Colors-LE Domain Security
  slug: letools-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: letools-dev
tags:
- Company
- Developer Tools
- Data Validation
- AI Safety
- Open Source
website: https://letools.dev/
---
