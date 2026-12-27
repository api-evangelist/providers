---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: lobstr.io Agentic Access
  operation_count: 15
  slug: lobstr-io-agentic-access
  summary_line: 15 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lobstr.io
  baseurl_source: declared
  description: The Accounts API from lobstr.io, for accounts.
  name: lobstr.io Accounts API
  slug: lobstr-io-accounts-api
- baseURL: https://api.lobstr.io
  baseurl_source: declared
  description: The Balance API from lobstr.io, for balance.
  name: lobstr.io Balance API
  slug: lobstr-io-balance-api
- baseURL: https://api.lobstr.io
  baseurl_source: declared
  description: The Catalog API from lobstr.io, for catalog.
  name: lobstr.io Catalog API
  slug: lobstr-io-catalog-api
- baseURL: https://api.lobstr.io
  baseurl_source: declared
  description: The Feedback API from lobstr.io, for feedback.
  name: lobstr.io Feedback API
  slug: lobstr-io-feedback-api
- baseURL: https://api.lobstr.io
  baseurl_source: declared
  description: The Oauth API from lobstr.io, for oauth.
  name: lobstr.io OAuth API
  slug: lobstr-io-oauth-api
- baseURL: https://api.lobstr.io
  baseurl_source: declared
  description: The Run API from lobstr.io, for run.
  name: lobstr.io Run API
  slug: lobstr-io-run-api
- baseURL: https://api.lobstr.io
  baseurl_source: declared
  description: The Runs API from lobstr.io, for runs.
  name: lobstr.io Runs API
  slug: lobstr-io-runs-api
artifact_total: 22
asyncapis:
- description: ''
  name: Lobstr Io Webhooks
  slug: lobstr-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/lobstr-io/agentic-access/lobstr-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lobstr-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lobstr-io/rate-limits/lobstr-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lobstr-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lobstr-io/plans/lobstr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lobstr-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lobstr-io/rules/lobstr-io-rules.yml
  title: ''
  type: Spectral
  url: rules/lobstr-io-rules.yml
- group: design
  href: https://artifacts.apis.io/lobstr-io/json-ld/lobstr-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lobstr-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/lobstr-io/vocabulary/lobstr-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lobstr-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lobstr-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lobstr-io/asyncapi/lobstr-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lobstr-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lobstr-io/data-model/lobstr-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lobstr-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/lobstr-io/cli/lobstr-io-cli.yml
  title: ''
  type: CLI
  url: cli/lobstr-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/lobstr-io/changelog/lobstr-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lobstr-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/lobstr-io/conventions/lobstr-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lobstr-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/lobstr-io/conventions/lobstr-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lobstr-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lobstr-io/authentication/lobstr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lobstr-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/lobstr-io/errors/lobstr-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lobstr-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lobstr-io/conformance/lobstr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lobstr-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lobstr-io/llms/lobstr-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lobstr-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/lobstr-io/well-known/lobstr-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lobstr-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/lobstr-io/hosts/lobstr-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lobstr-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/lobstr-io/vendors/lobstr-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lobstr-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/lobstr-io/packages/lobstr-io-packages.yml
  title: ''
  type: SDKs
  url: packages/lobstr-io-packages.yml
- group: build
  href: https://artifacts.apis.io/lobstr-io/packages/lobstr-io-packages.yml
  title: ''
  type: Packages
  url: packages/lobstr-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lobstr.io/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.lobstr.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lobstr.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lobstr.io/legal/privacy-notice
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lobstr.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lobstrio
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lobstr.io/changelog/v2
- group: company
  title: ''
  type: Blog
  url: https://www.lobstr.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lobstr.io/reference/run
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lobstr.io/quickstart
- group: auth
  href: https://artifacts.apis.io/lobstr-io/security/lobstr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lobstr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lobstr.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lobstr.io
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lobstrio/lobstr-mcp
created: '2026-12-05'
description: lobstr.io provides a web data API that extracts and normalises information from public sites such as local businesses, reviews, hotels, product listings, news articles and social media posts. It returns a fixed‑schema JSON response for each page, enabling AI agents and developers to retrieve consistent data quickly. The service includes an MCP server for authentication and rate‑limit management, and offers a free plan for developers.
image: https://www.lobstr.io/og/page/home
json_schemas:
- name: Account
  property_count: 11
  slug: lobstr-io-account
- name: ConnectAccount
  property_count: 5
  slug: lobstr-io-connect-account
- name: facebook_marketplace.conversations.list.Answer
  property_count: 18
  slug: lobstr-io-facebook-marketplace-conversations-list-answer
- name: facebook_marketplace.listings.search.Answer
  property_count: 18
  slug: lobstr-io-facebook-marketplace-listings-search-answer
- name: facebook_marketplace.messages.list.Answer
  property_count: 18
  slug: lobstr-io-facebook-marketplace-messages-list-answer
- name: Run
  property_count: 15
  slug: lobstr-io-run
jsonld:
- class_count: 120
  name: Lobstr Io Context
  property_count: 428
  slug: lobstr-io-context
layout: provider
modified: '2026-12-05'
name: lobstr.io
nav: Providers
network: true
overview: 'lobstr.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Accounts API, Balance API, Catalog API, and 4 more. Tagged areas include Data Extraction, Web Scraping, AI Integration, JSON:API, and MCP.


  The lobstr.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  lobstr.io''s developer surface includes CLI, changelog, authentication, support, pricing, engineering blog, API reference, and 29 more developer resources.'
plans:
- name: lobstr.io Plans Pricing
  plan_count: 4
  slug: lobstr-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: lobstr.io Rate Limits
  slug: lobstr-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: lobstr.io API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: lobstr-io-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.75
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lobstr-io/lobstr-io-2026-12-08T225108.png
security:
- kind: authentication
  name: lobstr.io Authentication
  slug: lobstr-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: lobstr.io Domain Security
  slug: lobstr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: lobstr-io-run-operation
  slug: lobstr-io-run-operation
  url: https://artifacts.apis.io/lobstr-io/skills/lobstr-io-run-operation.md
slug: lobstr-io
tags:
- Data Extraction
- Web Scraping
- AI Integration
- JSON:API
- MCP
website: https://www.lobstr.io
---
