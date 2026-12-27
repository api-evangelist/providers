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
- description: Kled provides a private marketplace platform for buying and selling shares of pre‑IPO companies.
  name: Kled API
  slug: kled-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/kled/hosts/kled-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kled-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kled.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kled.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.kled.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.kled.ai/category/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.kled.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/kled/security/kled-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kled-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kled.ai/
coverage:
  checked: '2026-12-05'
  detail: Documentation pages are HTML only and no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contracts were found.
  evidence:
  - status: 200
    url: https://help.kled.ai/category/getting-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Kled is a private company listed on the Forge marketplace, which provides a platform for buying and selling shares of pre‑IPO companies. The Forge listing includes basic information about Kled’s market presence and investor categories, indicating it operates within the private‑company investment ecosystem.
image: https://framerusercontent.com/images/u2Sb91duBm0Pw1FoKS4uk019M3c.png
layout: provider
modified: '2026-12-05'
name: Kled
nav: Providers
network: true
overview: 'Kled is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Private Company, Investment, Marketplace, Pre-IPO, and Finance.


  Kled''s developer surface includes engineering blog, getting-started guide, documentation, and 6 more developer resources.'
random_paper: 16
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
    artifact_dirs: 8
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.1
  provenance: null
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
screenshot: https://apis.io/screenshots/kled/kled-2026-12-08T223208.png
security:
- kind: domain-security
  name: Kled Domain Security
  slug: kled-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kled
tags:
- Private Company
- Investment
- Marketplace
- Pre-IPO
- Finance
website: https://www.kled.ai/
---
