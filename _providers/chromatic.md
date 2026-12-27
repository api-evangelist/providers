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
  band: agent-ready
  band_gated_from: agent-native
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
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://index.chromatic.com/graphql
  baseurl_source: declared
  description: Query builds produced by the Chromatic CLI - the `build(id)` and `project.lastBuild(...)` GraphQL fields expose build number, status (IN_PROGRESS, PASSED, PENDING, ACCEPTED, DENIED, BROKEN, FAILED), r
  name: Chromatic Builds API
  slug: chromatic-builds-api
- baseURL: https://index.chromatic.com/graphql
  baseurl_source: declared
  description: Inspect and act on individual visual tests. A Test carries its status, result, baseline, and per-browser snapshot comparisons (TestComparison with base/head captures and pixel diffs). The `reviewTest`
  name: Chromatic Tests and Review API
  slug: chromatic-tests-review-api
- baseURL: https://index.chromatic.com/graphql
  baseurl_source: declared
  description: Resolve project and account context. The `project(id)` field returns the project name, enabled features (uiReview, uiTests), branch names, project token, and manage/web URLs; `account(id)` and `viewer
  name: Chromatic Projects and Accounts API
  slug: chromatic-projects-accounts-api
- baseURL: https://index.chromatic.com/graphql
  baseurl_source: declared
  description: Read the published Storybook and its structure. The `storybook(url)` query and the Story and Component node types expose the components and stories captured in a build, their CSF story IDs, test param
  name: Chromatic Storybook and Stories API
  slug: chromatic-storybook-stories-api
artifact_total: 11
collections:
- collection_type: open
  name: Chromatic Public GraphQL API
  slug: open-chromatic
common:
- group: auth
  href: https://artifacts.apis.io/chromatic/security/chromatic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chromatic-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chromaui
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chromaticcom
- group: company
  title: ''
  type: Website
  url: https://www.chromatic.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.chromatic.com/docs/
- group: commercial
  href: https://artifacts.apis.io/chromatic/plans/chromatic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chromatic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chromatic/rate-limits/chromatic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chromatic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chromatic/finops/chromatic-finops.yml
  title: ''
  type: FinOps
  url: finops/chromatic-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.chromatic.com/blog/
created: '2026-07-11'
description: Chromatic is a cloud visual testing and UI review platform built by the maintainers of Storybook. It captures snapshots of components and pages across cloud browsers, then compares each new snapshot to a stored baseline to catch visual regressions in appearance, layout, fonts, and color. Chromatic runs visual tests, interaction tests, and accessibility (axe) tests against Storybook, Playwright, and Cypress, with UI Review, TurboSnap change detection, and Git/CI integration. Its primary developer surface is the Chromatic CLI, which uploads builds and drives testing over a documented public GraphQL API at index.chromatic.com used by the CLI and the Storybook Visual Tests addon.
finops:
- has_sources: true
  method: generated
  name: Chromatic Finops
  primary_unit: ''
  service_category: Developer Tools and Testing
  slug: chromatic-finops
  template: false
graphqls:
- description: Chromatic is a cloud visual testing and UI review platform built by the maintainers
  name: Chromatic GraphQL API
  slug: chromatic-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chromatic.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.chromatic.com over HTTP.
  name: Chromatic MCP Server
  slug: chromatic
modified: '2026-07-11'
name: Chromatic
nav: Providers
network: true
overview: 'Chromatic is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Builds API, Tests and Review API, Projects and Accounts API, and 1 more. Tagged areas include Visual Testing, Visual Regression, Storybook, UI Testing, and Snapshot Testing.


  Chromatic''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Chromatic Plans Pricing
  plan_count: 4
  slug: chromatic-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: Chromatic Rate Limits
  slug: chromatic-rate-limits
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 24.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.66
  coverage:
    artifact_dirs: 12
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 45.1
    developer_ergonomics: 15.8
    discoverability: 73.3
    operational_transparency: 11.9
  previous_composite: 22.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chromatic/chromatic-2026-07-25T205300.png
security:
- kind: domain-security
  name: Chromatic Domain Security
  slug: chromatic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chromatic
tags:
- Visual Testing
- Visual Regression
- Storybook
- UI Testing
- Snapshot Testing
- Frontend
- GraphQL
website: https://www.chromatic.com
---
