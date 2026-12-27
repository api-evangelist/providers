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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Indiegogo Agentic Access
  operation_count: 3
  slug: indiegogo-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://www.indiegogo.com/api/public
  baseurl_source: declared
  description: The Creators API from Indiegogo — 1 operation(s) for creators.
  name: Indiegogo Creators API
  slug: indiegogo-creators-api
- baseURL: https://www.indiegogo.com/api/public
  baseurl_source: declared
  conformant_ops: 0
  description: The Projects API from Indiegogo — 2 operation(s) for projects.
  name: Indiegogo Projects API
  slug: indiegogo-projects-api
artifact_total: 10
collections:
- collection_type: open
  name: Indiegogo Public Creators API
  slug: open-indiegogo-creators-api
- collection_type: open
  name: Indiegogo Public Creators Projects API
  slug: open-indiegogo-projects-api
common:
- group: other
  href: https://artifacts.apis.io/indiegogo/overlays/indiegogo-public-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/indiegogo-public-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.indiegogo.com/category/617-developer-resources
- group: docs
  title: ''
  type: Documentation
  url: https://help.indiegogo.com/article/616-indiegogo-public-api
- group: docs
  title: ''
  type: APIReference
  url: https://help.indiegogo.com/category/617-developer-resources
- group: operate
  title: ''
  type: Support
  url: https://support.indiegogo.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.indiegogo.com/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/indiegogo
- group: commercial
  title: ''
  type: Pricing
  url: https://www.indiegogo.com/en/info/fees
- group: start
  title: ''
  type: SignUp
  url: https://www.indiegogo.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.indiegogo.com/about/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.indiegogo.com/about/privacy
- group: auth
  href: https://artifacts.apis.io/indiegogo/authentication/indiegogo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/indiegogo-authentication.yml
- group: design
  href: https://artifacts.apis.io/indiegogo/errors/indiegogo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/indiegogo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/indiegogo/conventions/indiegogo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/indiegogo-conventions.yml
- group: design
  href: https://artifacts.apis.io/indiegogo/data-model/indiegogo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/indiegogo-data-model.yml
- group: agent
  href: https://artifacts.apis.io/indiegogo/mcp/indiegogo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/indiegogo-mcp.yml
- group: design
  href: https://artifacts.apis.io/indiegogo/conformance/indiegogo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indiegogo-conformance.yml
- group: design
  href: https://artifacts.apis.io/indiegogo/lifecycle/indiegogo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/indiegogo-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/indiegogo/well-known/indiegogo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/indiegogo-well-known.yml
- group: build
  href: https://artifacts.apis.io/indiegogo/packages/indiegogo-packages.yml
  title: ''
  type: Packages
  url: packages/indiegogo-packages.yml
- group: agent
  href: https://artifacts.apis.io/indiegogo/llms/indiegogo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/indiegogo-llms.txt
- group: agent
  href: https://artifacts.apis.io/indiegogo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/indiegogo/agentic-access/indiegogo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/indiegogo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/indiegogo/security/indiegogo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indiegogo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.indiegogo.com/
- group: other
  href: https://artifacts.apis.io/indiegogo/privacy/indiegogo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/indiegogo-privacy-policy.yml
created: '2026-07-17'
description: Indiegogo is a global crowdfunding platform where entrepreneurs, inventors, and creators raise money for products, creative works, and community projects through campaigns backed by individual contributors. Founded in 2008, it is one of the largest reward-based crowdfunding sites alongside Kickstarter, and it also runs InDemand for ongoing post-campaign fundraising. For developers, Indiegogo publishes a read-only Public API (https://www.indiegogo.com/api/public) that returns creators and active crowdfunding projects without authentication, with responses cached for a short duration. A separate, now-deprecated Partner API (api.indiegogo.com) previously offered token-authenticated access to campaign, perk, contribution, and comment data. This profile was seeded from VC-portfolio sourcing and enriched by the API Evangelist pipeline against the live public endpoints.
image: https://avatars.githubusercontent.com/u/889441?v=4
layout: provider
modified: '2026-07-19'
name: Indiegogo
nav: Providers
network: true
overview: 'Indiegogo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Creators API and Projects API. Tagged areas include Company, Consumer, Crowdfunding, Fundraising, and Campaigns.


  The Indiegogo catalog on APIs.io includes 1 Spectral governance ruleset.


  Indiegogo''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 19 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Indiegogo API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: indiegogo-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 41.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.0
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/indiegogo/indiegogo-2026-07-25T222320.png
security:
- kind: authentication
  name: Indiegogo Authentication
  slug: indiegogo-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: Indiegogo Domain Security
  slug: indiegogo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Discover active Indiegogo crowdfunding projects
  slug: indiegogo-discover-projects
  url: https://artifacts.apis.io/indiegogo/skills/indiegogo-discover-projects.md
- name: Look up an Indiegogo creator
  slug: indiegogo-lookup-creator
  url: https://artifacts.apis.io/indiegogo/skills/indiegogo-lookup-creator.md
slug: indiegogo
tags:
- Company
- Consumer
- Crowdfunding
- Fundraising
- Campaigns
- Payments
- Marketplace
- Creators
website: https://www.indiegogo.com/
---
