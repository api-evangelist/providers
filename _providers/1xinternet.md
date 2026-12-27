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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/1xinternet/llms/1xinternet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1xinternet-llms.txt
- group: other
  href: https://artifacts.apis.io/1xinternet/hosts/1xinternet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/1xinternet-hosts.yml
- group: other
  href: https://artifacts.apis.io/1xinternet/vendors/1xinternet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/1xinternet-vendors.yml
- group: auth
  href: https://artifacts.apis.io/1xinternet/security/1xinternet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1xinternet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://1xinternet.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/1xINTERNET
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.1xinternet.com/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.1xinternet.com/es/aviso-legal
- group: other
  title: ''
  type: Leadership
  url: https://www.1xinternet.com/en/about-us
coverage:
  checked: '2026-11-24'
  detail: 1xINTERNET is a Drupal digital agency whose llms.txt site index lists services, projects and blog posts but no API, developer docs or contract, and no api.1xinternet.com host resolves.
  evidence:
  - status: 200
    url: https://www.1xinternet.com/llms.txt
  - status: 200
    url: https://1xinternet.com/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: 1xINTERNET GmbH is a Frankfurt-based full-service digital agency (founded in Germany, with teams in Spain and Iceland) that builds Drupal-based websites, content management, multisite platforms and Drupal AI features for businesses. It publishes an llms.txt site index but no public API, developer program or machine-readable API contract of its own; its open-source work is Drupal modules in the 1xINTERNET GitHub organization.
image: https://www.1xinternet.com/sites/default/files/styles/social_media/public/2024-11/digital-agency-preview.png.jpg?h=d8102449&itok=ayeRzNFJ
layout: provider
modified: '2026-11-24'
name: 1xINTERNET
nav: Providers
network: true
overview: 1xINTERNET is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Agency, Drupal, Content Management, and Artificial Intelligence.
random_paper: 2
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 9.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.82
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance: null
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
screenshot: https://apis.io/screenshots/1xinternet/1xinternet-2026-12-08T090431.png
security:
- kind: domain-security
  name: 1xINTERNET Domain Security
  slug: 1xinternet-domain-security
  summary_line: TLSv1.3 · HSTS
slug: 1xinternet
tags:
- Company
- Digital Agency
- Drupal
- Content Management
- Artificial Intelligence
- Web Development
website: https://1xinternet.com/
---
