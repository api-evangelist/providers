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
- description: 'Read-only WordPress REST namespace (nbb/v1) serving the neobank.ninja directory: paginated neobank listings, single bank by slug, the full catalog and dataset, the content-type schema, and site route/'
  name: neobank.ninja Directory API
  slug: neobank-ninja-directory-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/neobank-ninja/llms/neobank-ninja-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neobank-ninja-llms.txt
- group: other
  href: https://artifacts.apis.io/neobank-ninja/hosts/neobank-ninja-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neobank-ninja-hosts.yml
- group: auth
  href: https://artifacts.apis.io/neobank-ninja/security/neobank-ninja-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neobank-ninja-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neobank.ninja
- group: docs
  title: ''
  type: Documentation
  url: https://neobank.ninja/data/
- group: company
  title: ''
  type: Blog
  url: https://neobank.ninja/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://neobank.ninja/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://neobank.ninja/changelog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neobank.ninja/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neobank.ninja/privacy/
- group: operate
  title: ''
  type: Support
  url: https://neobank.ninja/contact/
coverage:
  checked: '2026-11-27'
  detail: neobank.ninja serves a read-only WordPress REST namespace (wp-json/nbb/v1) and a JSON dataset, but publishes no OpenAPI or other contract and its docs pages are a JavaScript shell, so only the WordPress route index (routes, methods, no parameter schemas) is machine-readable.
  evidence:
  - status: 200
    url: https://neobank.ninja/wp-json/nbb/v1/
  - status: 404
    url: https://neobank.ninja/openapi.json
  - status: 200
    url: https://neobank.ninja/data/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: neobank.ninja is a WordPress-managed directory for comparing neobanks, cards, custody models and supported markets, with companion listings of investors, infrastructure providers, partner services, jobs, guides and news. It publishes its directory as an open JSON dataset (data.json) and a read-only WordPress REST namespace (nbb/v1) exposing banks, catalog, dataset, schema and site routes, with discovery data attributed to the MIT-licensed neobankbeat open directory.
image: https://neobank.ninja/wp-content/uploads/2026/11/neobank-ninja-supplied-NeoBank-Ninja-Social-Banner.png
layout: provider
modified: '2026-11-27'
name: neobank.ninja
nav: Providers
network: true
overview: 'neobank.ninja is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Neobanks, Banking, Fintech, and Directories.


  neobank.ninja''s developer surface includes documentation, engineering blog, changelog, support, and 7 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.02
      facet: regulatory
      mean: 20.4
      score: 6.9
      weight: 0.15
    base: 18.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.14
  coverage:
    artifact_dirs: 11
    catalog_earned: 42.4
    catalog_earned_first_party: 0.0
    catalog_gap: 72.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: neobank.ninja Domain Security
  slug: neobank-ninja-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neobank-ninja
tags:
- Company
- Neobanks
- Banking
- Fintech
- Directories
- Open Data
- WordPress
website: https://neobank.ninja
---
