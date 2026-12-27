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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: SweetValueLab Agentic Access
  operation_count: 35
  slug: sweetvaluelab-com-agentic-access
  summary_line: 35 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.sweetvaluelab.com
  baseurl_source: declared
  description: Who a personal API token belongs to. Tokens themselves are minted and revoked by a signed-in person in the browser, not here.
  name: SweetValueLab Account API
  slug: sweetvaluelab-com-account-api
- baseURL: https://api.sweetvaluelab.com
  baseurl_source: declared
  description: The AI bubble tracker behind /tools/ai-bubble.
  name: SweetValueLab AI bubble API
  slug: sweetvaluelab-com-ai-bubble-api
- baseURL: https://api.sweetvaluelab.com
  baseurl_source: declared
  description: Writing, revising and submitting guest posts for the blog, and the byline they carry. Every operation needs a personal API token.
  name: SweetValueLab Authoring API
  slug: sweetvaluelab-com-authoring-api
- baseURL: https://api.sweetvaluelab.com
  baseurl_source: declared
  description: Reporting dates.
  name: SweetValueLab Calendar API
  slug: sweetvaluelab-com-calendar-api
- baseURL: https://api.sweetvaluelab.com
  baseurl_source: declared
  description: 'Tickers outside the covered universe: search and a profile-only overview.'
  name: SweetValueLab Long tail API
  slug: sweetvaluelab-com-long-tail-api
- baseURL: https://api.sweetvaluelab.com
  baseurl_source: declared
  description: 'The partner list — the sites in the Partners column of the footer on https://sweetvaluelab.com/ — and the application a site (or its agent) sends to be listed: https://sweetvaluelab.com/partners/apply'
  name: SweetValueLab Partners API
  slug: sweetvaluelab-com-partners-api
- baseURL: https://api.sweetvaluelab.com
  baseurl_source: declared
  description: U.S. Treasury yields and the discount rate behind the valuations.
  name: SweetValueLab Rates API
  slug: sweetvaluelab-com-rates-api
- baseURL: https://api.sweetvaluelab.com
  baseurl_source: declared
  description: The Restaurant 10 index of US fast-food chains.
  name: SweetValueLab Restaurants API
  slug: sweetvaluelab-com-restaurants-api
- baseURL: https://api.sweetvaluelab.com
  baseurl_source: declared
  description: 'Banks, REITs and software: per-sector health cards on the metrics that sector is actually read on.'
  name: SweetValueLab Sector boards API
  slug: sweetvaluelab-com-sector-boards-api
- baseURL: https://api.sweetvaluelab.com
  baseurl_source: declared
  description: The daily market sentiment gauge.
  name: SweetValueLab Sentiment API
  slug: sweetvaluelab-com-sentiment-api
- baseURL: https://api.sweetvaluelab.com
  baseurl_source: declared
  description: The covered universe of large US companies.
  name: SweetValueLab Stocks API
  slug: sweetvaluelab-com-stocks-api
- baseURL: https://api.sweetvaluelab.com
  baseurl_source: declared
  description: 13F portfolios of tracked long-only managers.
  name: SweetValueLab Superinvestors API
  slug: sweetvaluelab-com-superinvestors-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/sweetvaluelab-com/capabilities/sweetvaluelab-com-capability-edges.yml
  title: SweetValueLab Business Capability Map
  type: CapabilityMap
  url: capabilities/sweetvaluelab-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sweetvaluelab-com/agentic-access/sweetvaluelab-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sweetvaluelab-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sweetvaluelab-com/rules/sweetvaluelab-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sweetvaluelab-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sweetvaluelab-com/json-ld/sweetvaluelab-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sweetvaluelab-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sweetvaluelab-com/vocabulary/sweetvaluelab-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sweetvaluelab-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sweetvaluelab-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sweetvaluelab-com/data-model/sweetvaluelab-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sweetvaluelab-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/sweetvaluelab-com/errors/sweetvaluelab-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sweetvaluelab-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sweetvaluelab-com/conformance/sweetvaluelab-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sweetvaluelab-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sweetvaluelab-com/llms/sweetvaluelab-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sweetvaluelab-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sweetvaluelab-com/a2a/sweetvaluelab-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sweetvaluelab-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sweetvaluelab-com/well-known/sweetvaluelab-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sweetvaluelab-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sweetvaluelab-com/hosts/sweetvaluelab-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sweetvaluelab-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sweetvaluelab-com/vendors/sweetvaluelab-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sweetvaluelab-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sweetvaluelab.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://sweetvaluelab.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sweetvaluelab.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://sweetvaluelab.com/news
- group: start
  title: ''
  type: Login
  url: https://sweetvaluelab.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://sweetvaluelab.com/blog
- group: auth
  href: https://artifacts.apis.io/sweetvaluelab-com/authentication/sweetvaluelab-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sweetvaluelab-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sweetvaluelab-com/security/sweetvaluelab-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sweetvaluelab-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sweetvaluelab.com/
- group: docs
  title: ''
  type: APIReference
  url: https://sweetvaluelab.com/openapi.json
- group: docs
  title: ''
  type: Documentation
  url: https://sweetvaluelab.com/openapi.json
created: '2026-11-25'
description: SweetValueLab provides free US stock grades and comprehensive financial data tools, offering investors access to stock lists, company comparisons, and valuation models without ads or account requirements. The platform aggregates public filings, SEC data, and market information to deliver sortable stock rankings, sector analyses, and custom calculators for banks, REITs, software, and more.
image: https://sweetvaluelab.com/og-default.png
json_schemas:
- name: Envelope
  property_count: 6
  slug: sweetvaluelab-com-envelope
- name: PostDocument
  property_count: 3
  slug: sweetvaluelab-com-post-document
- name: Post
  property_count: 19
  slug: sweetvaluelab-com-post
- name: PrecheckReport
  property_count: 3
  slug: sweetvaluelab-com-precheck-report
- name: ProfileInput
  property_count: 5
  slug: sweetvaluelab-com-profile-input
jsonld:
- class_count: 7
  name: Sweetvaluelab Com Context
  property_count: 38
  slug: sweetvaluelab-com-context
layout: provider
modified: '2026-11-25'
name: SweetValueLab
nav: Providers
network: true
overview: 'SweetValueLab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, AI bubble API, Authoring API, and 9 more. Tagged areas include Company, Finance, Stocks, Data, and Tools.


  The SweetValueLab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SweetValueLab''s developer surface includes engineering blog, authentication, API reference, documentation, and 21 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: SweetValueLab API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 5
  slug: sweetvaluelab-com-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 43.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.09
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 32.0
    discoverability: 85.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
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
    score: 61.1
security:
- kind: authentication
  name: SweetValueLab Authentication
  slug: sweetvaluelab-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SweetValueLab Domain Security
  slug: sweetvaluelab-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: sweetvaluelab-com-apply-partner
  slug: sweetvaluelab-com-apply-partner
  url: https://artifacts.apis.io/sweetvaluelab-com/skills/sweetvaluelab-com-apply-partner.md
- name: sweetvaluelab-com-create-and-submit-post
  slug: sweetvaluelab-com-create-and-submit-post
  url: https://artifacts.apis.io/sweetvaluelab-com/skills/sweetvaluelab-com-create-and-submit-post.md
slug: sweetvaluelab-com
tags:
- Company
- Finance
- Stocks
- Data
- Tools
- Investor
website: https://sweetvaluelab.com/
---
