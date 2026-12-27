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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: LinkFetch Agentic Access
  operation_count: 32
  slug: linkfetch-io-agentic-access
  summary_line: 32 operations · 11 acting
api_count: 1
apis:
- baseURL: https://linkfetch.io
  baseurl_source: declared
  description: Through a LinkedIn account you connect in the dashboard.
  name: LinkFetch Accounts API
  slug: linkfetch-io-accounts-api
- baseURL: https://linkfetch.io
  baseurl_source: declared
  description: LinkFetch's own LinkedIn data. No LinkedIn account needed.
  name: LinkFetch AI functions API
  slug: linkfetch-io-ai-functions-api
- baseURL: https://linkfetch.io
  baseurl_source: declared
  description: Through a LinkedIn account you connect in the dashboard.
  name: LinkFetch Companies API
  slug: linkfetch-io-companies-api
- baseURL: https://linkfetch.io
  baseurl_source: declared
  description: LinkFetch's own LinkedIn data. No LinkedIn account needed.
  name: LinkFetch Jobs and companies API
  slug: linkfetch-io-jobs-and-companies-api
- baseURL: https://linkfetch.io
  baseurl_source: declared
  description: Through a LinkedIn account you connect in the dashboard.
  name: LinkFetch Jobs API
  slug: linkfetch-io-jobs-api
- baseURL: https://linkfetch.io
  baseurl_source: declared
  description: Through a LinkedIn account you connect in the dashboard.
  name: LinkFetch Messages API
  slug: linkfetch-io-messages-api
- baseURL: https://linkfetch.io
  baseurl_source: declared
  description: Through a LinkedIn account you connect in the dashboard.
  name: LinkFetch Network API
  slug: linkfetch-io-network-api
- baseURL: https://linkfetch.io
  baseurl_source: declared
  description: Through a LinkedIn account you connect in the dashboard.
  name: LinkFetch People API
  slug: linkfetch-io-people-api
- baseURL: https://linkfetch.io
  baseurl_source: declared
  description: Through a LinkedIn account you connect in the dashboard.
  name: LinkFetch Posts API
  slug: linkfetch-io-posts-api
- baseURL: https://linkfetch.io
  baseurl_source: declared
  description: LinkFetch's own LinkedIn data. No LinkedIn account needed.
  name: LinkFetch Your leads API
  slug: linkfetch-io-your-leads-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/linkfetch-io/capabilities/linkfetch-io-capability-edges.yml
  title: LinkFetch Business Capability Map
  type: CapabilityMap
  url: capabilities/linkfetch-io-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/linkfetch-io/vendors/linkfetch-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linkfetch-io-vendors.yml
- group: agent
  href: https://artifacts.apis.io/linkfetch-io/agentic-access/linkfetch-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linkfetch-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/linkfetch-io/plans/linkfetch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkfetch-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/linkfetch-io/rules/linkfetch-io-rules.yml
  title: ''
  type: Spectral
  url: rules/linkfetch-io-rules.yml
- group: design
  href: https://artifacts.apis.io/linkfetch-io/json-ld/linkfetch-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linkfetch-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/linkfetch-io/vocabulary/linkfetch-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linkfetch-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/linkfetch-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/linkfetch-io/data-model/linkfetch-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linkfetch-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://linkfetch.io/security
- group: design
  href: https://artifacts.apis.io/linkfetch-io/errors/linkfetch-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linkfetch-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/linkfetch-io/conformance/linkfetch-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linkfetch-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linkfetch-io/llms/linkfetch-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkfetch-io-llms.txt
- group: other
  href: https://artifacts.apis.io/linkfetch-io/hosts/linkfetch-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linkfetch-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linkfetch.io/terms
- group: auth
  title: ''
  type: Security
  url: https://linkfetch.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linkfetch.io/privacy
- group: start
  title: ''
  type: Login
  url: https://linkfetch.io/signin
- group: company
  title: ''
  type: Blog
  url: https://linkfetch.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.linkfetch.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.linkfetch.com/v1/watch
- group: docs
  title: ''
  type: APIReference
  url: https://linkfetch.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/linkfetch-io/authentication/linkfetch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkfetch-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linkfetch-io/security/linkfetch-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/linkfetch-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/linkfetch-io/security/linkfetch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkfetch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linkfetch.io/
created: '2026-11-17'
description: LinkFetch provides an AI interface to LinkedIn, allowing users to connect their LinkedIn accounts to Claude and perform tasks such as competitor analysis, lead generation, and inbox management. The platform emphasizes privacy, using only user‑connected accounts and public LinkedIn data without renting accounts or using stolen sessions. It offers free credits to start and aims for sustainable, long‑term operation.
image: https://linkfetch.io/opengraph-image
json_schemas:
- name: AiResult
  property_count: 1
  slug: linkfetch-io-ai-result
- name: CompanyListItem
  property_count: 12
  slug: linkfetch-io-company-list-item
- name: JobListItem
  property_count: 11
  slug: linkfetch-io-job-list-item
jsonld:
- class_count: 4
  name: Linkfetch Io Context
  property_count: 24
  slug: linkfetch-io-context
layout: provider
modified: '2026-11-17'
name: LinkFetch
nav: Providers
network: true
overview: 'LinkFetch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts API, AI functions API, Companies API, and 7 more. Tagged areas include Company, Artificial Intelligence, LinkedIn, Automation, and Productivity.


  The LinkFetch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LinkFetch''s developer surface includes engineering blog, documentation, API reference, authentication, and 22 more developer resources.'
plans:
- name: LinkFetch Plans Pricing
  plan_count: 3
  slug: linkfetch-io-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: LinkFetch API Rules
  rule_count: 66
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 4
  slug: linkfetch-io-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.89
  coverage:
    artifact_dirs: 25
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 77.0
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/linkfetch-io/linkfetch-io-2026-12-08T224831.png
security:
- kind: authentication
  name: LinkFetch Authentication
  slug: linkfetch-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: LinkFetch Domain Security
  slug: linkfetch-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LinkFetch Trust Center
  slug: linkfetch-io-trust-center
  summary_line: SOC 2, GDPR
skill_count: 5
skills:
- name: linkfetch-io-company-engagement
  slug: linkfetch-io-company-engagement
  url: https://artifacts.apis.io/linkfetch-io/skills/linkfetch-io-company-engagement.md
- name: linkfetch-io-invite-connection
  slug: linkfetch-io-invite-connection
  url: https://artifacts.apis.io/linkfetch-io/skills/linkfetch-io-invite-connection.md
- name: linkfetch-io-manage-leads
  slug: linkfetch-io-manage-leads
  url: https://artifacts.apis.io/linkfetch-io/skills/linkfetch-io-manage-leads.md
- name: linkfetch-io-search-and-view-post
  slug: linkfetch-io-search-and-view-post
  url: https://artifacts.apis.io/linkfetch-io/skills/linkfetch-io-search-and-view-post.md
- name: linkfetch-io-send-message-flow
  slug: linkfetch-io-send-message-flow
  url: https://artifacts.apis.io/linkfetch-io/skills/linkfetch-io-send-message-flow.md
slug: linkfetch-io
tags:
- Company
- Artificial Intelligence
- LinkedIn
- Automation
- Productivity
- Data
website: https://linkfetch.io/
---
