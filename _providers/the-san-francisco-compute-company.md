---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 30
  human_in_the_loop: 2
  name: The San Francisco Compute Company Agentic Access
  operation_count: 65
  slug: the-san-francisco-compute-company-agentic-access
  summary_line: 65 operations · 30 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: The authenticated account and logged-in user.
  name: The San Francisco Compute Company Account API
  slug: the-san-francisco-compute-company-account-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Deployment automations that maintain a fleet of instances, including spot deployments that buy capacity up to a maximum price.
  name: The San Francisco Compute Company Deployments API
  slug: the-san-francisco-compute-company-deployments-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: The Feature Flags API from The San Francisco Compute Company — 2 operation(s) for feature flags.
  name: The San Francisco Compute Company Feature Flags API
  slug: the-san-francisco-compute-company-feature-flags-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Custom machine images for instances.
  name: The San Francisco Compute Company Images API
  slug: the-san-francisco-compute-company-images-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Browse available instance SKU property definitions.
  name: The San Francisco Compute Company Instance SKU Catalog API
  slug: the-san-francisco-compute-company-instance-sku-catalog-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: The Instance SKUs API from The San Francisco Compute Company — 4 operation(s) for instance skus.
  name: The San Francisco Compute Company Instance SKUs API
  slug: the-san-francisco-compute-company-instance-skus-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Reusable instance configuration.
  name: The San Francisco Compute Company Instance Templates API
  slug: the-san-francisco-compute-company-instance-templates-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Spin up instances in a capacity to use your available compute.
  name: The San Francisco Compute Company Instances API
  slug: the-san-francisco-compute-company-instances-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: 'Read-only orderbook visibility: bid/ask spread, depth, open and filled orders, and historical fills, keyed on hardware requirements + delivery window.'
  name: The San Francisco Compute Company Orderbook API
  slug: the-san-francisco-compute-company-orderbook-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: 'Estimate an order before placing it: filled price, fee, and operational notices.'
  name: The San Francisco Compute Company Orders API
  slug: the-san-francisco-compute-company-orders-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: A bucket of owned compute balance over time.
  name: The San Francisco Compute Company Pools API
  slug: the-san-francisco-compute-company-pools-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Market automations that maintain capacity by placing buy/sell orders.
  name: The San Francisco Compute Company Procurements API
  slug: the-san-francisco-compute-company-procurements-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Read-only access to users within the caller's organization.
  name: The San Francisco Compute Company Users API
  slug: the-san-francisco-compute-company-users-api
- baseURL: https://api.sfcompute.com/preview/v2
  baseurl_source: declared
  description: Resource containers scoped to an account.
  name: The San Francisco Compute Company Workspaces API
  slug: the-san-francisco-compute-company-workspaces-api
artifact_total: 37
collections:
- collection_type: open
  name: sfc-api Account API
  slug: open-the-san-francisco-compute-company-account-api
- collection_type: open
  name: sfc-api Account Deployments API
  slug: open-the-san-francisco-compute-company-deployments-api
- collection_type: open
  name: sfc-api Account Feature Flags API
  slug: open-the-san-francisco-compute-company-feature-flags-api
- collection_type: open
  name: sfc-api Account Images API
  slug: open-the-san-francisco-compute-company-images-api
- collection_type: open
  name: sfc-api Account Instance SKU Catalog API
  slug: open-the-san-francisco-compute-company-instance-sku-catalog-api
- collection_type: open
  name: sfc-api Account Instance SKUs API
  slug: open-the-san-francisco-compute-company-instance-skus-api
- collection_type: open
  name: sfc-api Account Instance Templates API
  slug: open-the-san-francisco-compute-company-instance-templates-api
- collection_type: open
  name: sfc-api Account Instances API
  slug: open-the-san-francisco-compute-company-instances-api
- collection_type: open
  name: sfc-api Account Orderbook API
  slug: open-the-san-francisco-compute-company-orderbook-api
- collection_type: open
  name: sfc-api Account Orders API
  slug: open-the-san-francisco-compute-company-orders-api
- collection_type: open
  name: sfc-api Account Pools API
  slug: open-the-san-francisco-compute-company-pools-api
- collection_type: open
  name: sfc-api Account Procurements API
  slug: open-the-san-francisco-compute-company-procurements-api
- collection_type: open
  name: sfc-api Account Users API
  slug: open-the-san-francisco-compute-company-users-api
- collection_type: open
  name: sfc-api Account Workspaces API
  slug: open-the-san-francisco-compute-company-workspaces-api
common:
- group: company
  title: ''
  type: Blog
  url: https://sfcompute.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://sfcompute.com/news/rss.xml
- group: commercial
  href: https://artifacts.apis.io/the-san-francisco-compute-company/plans/the-san-francisco-compute-company-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-san-francisco-compute-company-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.sfcompute.com/
- group: other
  href: https://artifacts.apis.io/the-san-francisco-compute-company/capabilities/the-san-francisco-compute-company-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/the-san-francisco-compute-company-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sfcompute.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sfcompute.com/preview/using-the-api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sfcompute.com/preview/api-reference/account/get-the-authenticated-account-and-logged-in-user
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sfcompute.com/preview/quick-start
- group: company
  title: ''
  type: Blog
  url: https://sfcompute.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://sfcompute.com/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.sfcompute.com/preview/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sfcompute
- group: operate
  title: ''
  type: Support
  url: mailto:support@sfcompute.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sfcompute.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://sfcompute.com/prices
- group: start
  title: ''
  type: SignUp
  url: https://sfcompute.com/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://sfcompute.com/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sfcompute.com/legal
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sfcompute.com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sfcompute
- group: build
  href: https://artifacts.apis.io/the-san-francisco-compute-company/packages/the-san-francisco-compute-company-packages.yml
  title: ''
  type: Packages
  url: packages/the-san-francisco-compute-company-packages.yml
- group: build
  href: https://artifacts.apis.io/the-san-francisco-compute-company/packages/the-san-francisco-compute-company-packages.yml
  title: ''
  type: SDKs
  url: packages/the-san-francisco-compute-company-packages.yml
- group: build
  href: https://artifacts.apis.io/the-san-francisco-compute-company/cli/the-san-francisco-compute-company-cli.yml
  title: ''
  type: CLI
  url: cli/the-san-francisco-compute-company-cli.yml
- group: agent
  href: https://artifacts.apis.io/the-san-francisco-compute-company/mcp/the-san-francisco-compute-company-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/the-san-francisco-compute-company-mcp.yml
- group: agent
  href: https://artifacts.apis.io/the-san-francisco-compute-company/llms/the-san-francisco-compute-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-san-francisco-compute-company-llms.txt
- group: agent
  href: https://artifacts.apis.io/the-san-francisco-compute-company/well-known/the-san-francisco-compute-company-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-san-francisco-compute-company-well-known.yml
- group: auth
  href: https://artifacts.apis.io/the-san-francisco-compute-company/authentication/the-san-francisco-compute-company-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-san-francisco-compute-company-authentication.yml
- group: design
  href: https://artifacts.apis.io/the-san-francisco-compute-company/conventions/the-san-francisco-compute-company-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-san-francisco-compute-company-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-san-francisco-compute-company/conventions/the-san-francisco-compute-company-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/the-san-francisco-compute-company-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-san-francisco-compute-company/errors/the-san-francisco-compute-company-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-san-francisco-compute-company-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-san-francisco-compute-company/lifecycle/the-san-francisco-compute-company-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/the-san-francisco-compute-company-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.sfcompute.com/preview/roadmap
- group: operate
  href: https://artifacts.apis.io/the-san-francisco-compute-company/changelog/the-san-francisco-compute-company-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/the-san-francisco-compute-company-changelog.yml
- group: design
  href: https://artifacts.apis.io/the-san-francisco-compute-company/data-model/the-san-francisco-compute-company-data-model.yml
  title: ''
  type: DataModel
  url: data-model/the-san-francisco-compute-company-data-model.yml
- group: design
  href: https://artifacts.apis.io/the-san-francisco-compute-company/conformance/the-san-francisco-compute-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-san-francisco-compute-company-conformance.yml
- group: other
  href: https://artifacts.apis.io/the-san-francisco-compute-company/overlays/the-san-francisco-compute-company-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/the-san-francisco-compute-company-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/the-san-francisco-compute-company/security/the-san-francisco-compute-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-san-francisco-compute-company-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/the-san-francisco-compute-company/skills/the-san-francisco-compute-company-sf-cli.md
  title: ''
  type: AgentSkill
  url: skills/the-san-francisco-compute-company-sf-cli.md
- group: agent
  href: https://artifacts.apis.io/the-san-francisco-compute-company/agentic-access/the-san-francisco-compute-company-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-san-francisco-compute-company-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/the-san-francisco-compute-company/terms/the-san-francisco-compute-company-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-san-francisco-compute-company-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/the-san-francisco-compute-company/deprecation/the-san-francisco-compute-company-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/the-san-francisco-compute-company-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/the-san-francisco-compute-company/compliance/the-san-francisco-compute-company-compliance.yml
  title: ''
  type: Attestations
  url: compliance/the-san-francisco-compute-company-compliance.yml
- group: other
  href: https://artifacts.apis.io/the-san-francisco-compute-company/eligibility/the-san-francisco-compute-company-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-san-francisco-compute-company-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/the-san-francisco-compute-company/data-license/the-san-francisco-compute-company-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/the-san-francisco-compute-company-data-license.yml
created: '2026-07-17'
description: The San Francisco Compute Company (SF Compute) runs large-scale, vetted GPU clusters and operates a compute marketplace where buyers reserve H100/H200 capacity by the hour and sellers resell unused compute back into the market with no long-term lock-in. Its public preview REST API (api.sfcompute.com, base path /preview/v2) and the `sf` CLI let developers buy and sell compute via orders and an orderbook, manage pools of reserved balance, launch and operate GPU instances from images and templates, run procurements and deployments, and organize resources across workspaces with roles, grants, and tags. Authentication is a Bearer token (sk_live_ API key). The API is documented on a Mintlify docs site with a per-operation OpenAPI reference, an llms.txt index, and an official agent skill.
finops:
- has_sources: true
  method: derived
  name: The San Francisco Compute Company Finops
  primary_unit: gpu/hr
  service_category: ''
  slug: the-san-francisco-compute-company-finops
  template: false
image: https://sfcompute.com/icon.svg
layout: provider
modified: '2026-10-06'
name: The San Francisco Compute Company
nav: Providers
network: true
overview: 'The San Francisco Compute Company publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Deployments API, Feature Flags API, and 11 more. Tagged areas include Company, GPU, Compute, Cloud Infrastructure, and Artificial Intelligence.


  The The San Francisco Compute Company catalog on APIs.io includes 1 Spectral governance ruleset.


  The San Francisco Compute Company''s developer surface includes engineering blog, documentation, API reference, getting-started guide, changelog, support, pricing, and 38 more developer resources.'
plans:
- name: The San Francisco Compute Company Plans Pricing
  plan_count: 3
  slug: the-san-francisco-compute-company-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: The San Francisco Compute Company API Rules
  rule_count: 62
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 11
  slug: the-san-francisco-compute-company-rules
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 15.1
      score: 18.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.07
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 69.5
    developer_ergonomics: 78.6
    discoverability: 71.7
    operational_transparency: 54.8
  previous_composite: 65.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/the-san-francisco-compute-company/the-san-francisco-compute-company-2026-08-17T082343.png
security:
- kind: authentication
  name: The San Francisco Compute Company Authentication
  slug: the-san-francisco-compute-company-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: The San Francisco Compute Company Domain Security
  slug: the-san-francisco-compute-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Buy compute and launch a GPU instance
  slug: the-san-francisco-compute-company-buy-and-launch
- name: Resell idle compute capacity
  slug: the-san-francisco-compute-company-sell-idle-compute
- name: sf-cli
  slug: the-san-francisco-compute-company-sf-cli
slug: the-san-francisco-compute-company
tags:
- Company
- GPU
- Compute
- Cloud Infrastructure
- Artificial Intelligence
- Machine Learning
- Compute Marketplace
- Reselling
- Infrastructure
website: https://www.sfcompute.com/
---
