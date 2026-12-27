---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''https://thelevelup.com'', ''status'': 302, ''note'': ''declared website redirects to https://www.grubhub.com/ — a different registrable domain (thelevelup.com -> grubhub.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.grubhub.com/blog/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/TheLevelUp/levelup-sdk-csharp/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/TheLevelUp/levelup-sdk-csharp/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/TheLevelUp/levelup-sdk-csharp/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://thelevelup.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TheLevelUp
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/TheLevelUp/levelup-sdk-csharp
- group: build
  href: https://artifacts.apis.io/levelup/packages/levelup-packages.yml
  title: ''
  type: Packages
  url: packages/levelup-packages.yml
- group: build
  href: https://artifacts.apis.io/levelup/packages/levelup-packages.yml
  title: ''
  type: SDKs
  url: packages/levelup-packages.yml
- group: auth
  href: https://artifacts.apis.io/levelup/authentication/levelup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/levelup-authentication.yml
- group: design
  href: https://artifacts.apis.io/levelup/conventions/levelup-conventions.yml
  title: ''
  type: Conventions
  url: conventions/levelup-conventions.yml
- group: design
  href: https://artifacts.apis.io/levelup/errors/levelup-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/levelup-problem-types.yml
- group: design
  href: https://artifacts.apis.io/levelup/lifecycle/levelup-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/levelup-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/levelup/lifecycle/levelup-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/levelup-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/levelup/conformance/levelup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/levelup-conformance.yml
- group: auth
  href: https://artifacts.apis.io/levelup/security/levelup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/levelup-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/levelup/llms/levelup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/levelup-llms.txt
created: '2026-07-17'
description: 'LevelUp (SCVNGR, Inc. d/b/a LevelUp) was a Boston-based mobile payments and customer-loyalty platform whose REST API let point-of-sale systems and e-commerce applications accept LevelUp payments, issue QR-code order tokens, manage merchant locations, and run merchant-funded loyalty and credit campaigns. The platform shipped first-party C#, Ruby and Java SDKs plus packaged point-of-sale adapters for Aloha, Micros 3700, Dinerware and Agilysys InfoGenesis. LevelUp was acquired by Grubhub in 2018 and the platform API is now RETIRED: the developer portal, API reference, sandbox and production hosts have all been decommissioned and thelevelup.com redirects to grubhub.com. This profile is a historical record reconstructed from LevelUp''s surviving first-party open-source SDKs and package feeds.'
image: https://avatars.githubusercontent.com/u/1521628?v=4
layout: provider
modified: '2026-10-06'
name: LevelUp
nav: Providers
network: true
overview: 'LevelUp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Payments, Mobile Payments, and Point-of-Sale.


  LevelUp''s developer surface includes engineering blog, authentication, and 15 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: base
      contribution: 0.97
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 15.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.23
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 25.0
  previous_composite: 16.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/levelup/levelup-2026-07-25T224952.png
security:
- kind: authentication
  name: LevelUp Authentication
  slug: levelup-authentication
  summary_line: apiKey/custom-token · 4 schemes
- kind: domain-security
  name: LevelUp Domain Security
  slug: levelup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: levelup
tags:
- Company
- Consumer
- Payments
- Mobile Payments
- Point-of-Sale
- Loyalty
- Restaurant
- Retired
website: https://thelevelup.com
---
