---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Infinite Giving Agentic Access
  operation_count: 20
  slug: infinite-giving-agentic-access
  summary_line: 20 operations · 11 acting
api_count: 1
apis:
- description: Infinite Giving provides financial management and donation platform services for nonprofits.
  name: Infinite Giving
  slug: infinite-giving
- baseURL: https://api.infinitegiving.com
  baseurl_source: declared
  description: Optional labels—such as a general fund, a capital project, or a specific ministry—that donors can select to direct a gift within a campaign. An organization may expose one designation or several, orde
  name: Infinite Giving Campaign Designations API
  slug: infinite-giving-campaign-designations-api
- baseURL: https://api.infinitegiving.com
  baseurl_source: declared
  description: Fundraising pages an organization publishes for supporters. A campaign carries the narrative, an optional goal, and the enabled ways to give—card or bank transfer, stock, crypto, or donor-advised fund
  name: Infinite Giving Campaigns API
  slug: infinite-giving-campaigns-api
- baseURL: https://api.infinitegiving.com
  baseurl_source: declared
  description: A contribution a donor initiates through Infinite Giving for an organization. It may be complete, in progress (for example, a pledged stock gift not yet received), or in another workflow state—providi
  name: Infinite Giving Donations API
  slug: infinite-giving-donations-api
- baseURL: https://api.infinitegiving.com
  baseurl_source: declared
  description: 'Nonprofit accounts: fetch an organization by id, or list organizations linked to a user with membership role and title.'
  name: Infinite Giving Organizations API
  slug: infinite-giving-organizations-api
- baseURL: https://api.infinitegiving.com
  baseurl_source: declared
  description: Endpoints for the signed-in user profile, including loading the current account without a user id in the path (`GET /v1/me`).
  name: Infinite Giving Users API
  slug: infinite-giving-users-api
artifact_total: 14
asyncapis:
- description: ''
  name: Infinite Giving Webhooks
  slug: infinite-giving-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/infinite-giving/agentic-access/infinite-giving-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infinite-giving-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/infinite-giving/rules/infinite-giving-rules.yml
  title: ''
  type: Spectral
  url: rules/infinite-giving-rules.yml
- group: design
  href: https://artifacts.apis.io/infinite-giving/json-ld/infinite-giving-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/infinite-giving-context.jsonld
- group: design
  href: https://artifacts.apis.io/infinite-giving/vocabulary/infinite-giving-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infinite-giving-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/infinite-giving/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/infinite-giving/asyncapi/infinite-giving-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/infinite-giving-webhooks.yml
- group: design
  href: https://artifacts.apis.io/infinite-giving/data-model/infinite-giving-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infinite-giving-data-model.yml
- group: auth
  href: https://artifacts.apis.io/infinite-giving/authentication/infinite-giving-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infinite-giving-authentication.yml
- group: design
  href: https://artifacts.apis.io/infinite-giving/errors/infinite-giving-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infinite-giving-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infinite-giving/conformance/infinite-giving-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infinite-giving-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infinite-giving/llms/infinite-giving-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinite-giving-llms.txt
- group: auth
  href: https://artifacts.apis.io/infinite-giving/well-known/infinite-giving-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/infinite-giving-help-security.txt
- group: agent
  href: https://artifacts.apis.io/infinite-giving/well-known/infinite-giving-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infinite-giving-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.infinitegiving.com/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.infinitegiving.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infinitegiving.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.infinitegiving.com/blog-category/news
- group: other
  title: ''
  type: Leadership
  url: https://www.infinitegiving.com/team/jay-love
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.infinitegiving.com/guide/getting-started/overview/index
- group: docs
  title: ''
  type: Documentation
  url: https://docs.infinitegiving.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infinitegiving
- group: other
  href: https://artifacts.apis.io/infinite-giving/hosts/infinite-giving-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/infinite-giving-hosts.yml
- group: other
  href: https://artifacts.apis.io/infinite-giving/vendors/infinite-giving-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/infinite-giving-vendors.yml
- group: auth
  href: https://artifacts.apis.io/infinite-giving/security/infinite-giving-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinite-giving-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infinitegiving.com
- group: company
  title: ''
  type: Blog
  url: https://www.infinitegiving.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.infinitegiving.com/company/pricing
- group: auth
  title: ''
  type: Security
  url: https://www.infinitegiving.com/company/security
- group: operate
  title: ''
  type: Support
  url: https://www.infinitegiving.com/company/about
created: '2026-12-04'
description: Infinite Giving provides a modern financial management platform for nonprofit organizations, enabling donors to contribute via stock, cryptocurrency, donor‑advised funds, and endowments. The service offers tools for cash‑reserve growth through investments, stewardship reporting, and compliance tracking, helping nonprofits achieve sustainable financial success.
image: https://cdn.prod.website-files.com/620a7f2798d2ee7063b0aac3/6792b336db61d3195bd79eb7_Feature%20Image%20for%20website.avif
jsonld:
- class_count: 69
  name: Infinite Giving Context
  property_count: 350
  slug: infinite-giving-context
layout: provider
modified: '2026-12-04'
name: Infinite Giving
nav: Providers
network: true
overview: 'Infinite Giving publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Campaign Designations API, Campaigns API, Donations API, and 3 more. Tagged areas include Company, Non-Profit, Fintech, Donations, and Financial Management.


  The Infinite Giving catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Infinite Giving''s developer surface includes authentication, getting-started guide, documentation, engineering blog, pricing, support, and 23 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Infinite Giving API Rules
  rule_count: 69
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 10
  slug: infinite-giving-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.54
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 46.7
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 41.3
    discoverability: 87.5
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/infinite-giving/infinite-giving-2026-12-08T220443.png
security:
- kind: authentication
  name: Infinite Giving Authentication
  slug: infinite-giving-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Infinite Giving Domain Security
  slug: infinite-giving-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: infinite-giving-list-and-get-donations
  slug: infinite-giving-list-and-get-donations
  url: https://artifacts.apis.io/infinite-giving/skills/infinite-giving-list-and-get-donations.md
- name: infinite-giving-manage-campaign-designations
  slug: infinite-giving-manage-campaign-designations
  url: https://artifacts.apis.io/infinite-giving/skills/infinite-giving-manage-campaign-designations.md
slug: infinite-giving
tags:
- Company
- Non-Profit
- Fintech
- Donations
- Financial Management
website: https://infinitegiving.com
---
