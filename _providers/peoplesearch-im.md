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
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: full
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: PeopleSearch.im Agentic Access
  operation_count: 6
  slug: peoplesearch-im-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://peoplesearch.im
  baseurl_source: spec
  description: The Credits API from PeopleSearch.im — 1 operation(s) for credits.
  name: PeopleSearch.im Credits API
  slug: peoplesearch-im-credits-api
- baseURL: https://peoplesearch.im
  baseurl_source: spec
  description: The Deliver API from PeopleSearch.im — 1 operation(s) for deliver.
  name: PeopleSearch.im Deliver API
  slug: peoplesearch-im-deliver-api
- baseURL: https://peoplesearch.im
  baseurl_source: spec
  description: The Email API from PeopleSearch.im — 1 operation(s) for email.
  name: PeopleSearch.im Email API
  slug: peoplesearch-im-email-api
- baseURL: https://peoplesearch.im
  baseurl_source: spec
  description: The Reveal API from PeopleSearch.im — 1 operation(s) for reveal.
  name: PeopleSearch.im Reveal API
  slug: peoplesearch-im-reveal-api
- baseURL: https://peoplesearch.im
  baseurl_source: spec
  description: The Search API from PeopleSearch.im — 1 operation(s) for search.
  name: PeopleSearch.im Search API
  slug: peoplesearch-im-search-api
- baseURL: https://peoplesearch.im
  baseurl_source: spec
  description: The Tools API from PeopleSearch.im — 1 operation(s) for tools.
  name: PeopleSearch.im Tools API
  slug: peoplesearch-im-tools-api
artifact_total: 16
common:
- group: commercial
  href: https://artifacts.apis.io/peoplesearch-im/finops/peoplesearch-im-finops.yml
  title: ''
  type: FinOps
  url: finops/peoplesearch-im-finops.yml
- group: agent
  href: https://artifacts.apis.io/peoplesearch-im/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/peoplesearch-im/integrations/peoplesearch-im-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/peoplesearch-im-integration-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://peoplesearch.im/support
- group: other
  href: https://artifacts.apis.io/peoplesearch-im/capabilities/peoplesearch-im-capability-edges.yml
  title: PeopleSearch.im Business Capability Map
  type: CapabilityMap
  url: capabilities/peoplesearch-im-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/peoplesearch-im/agentic-access/peoplesearch-im-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peoplesearch-im-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/peoplesearch-im/plans/peoplesearch-im-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peoplesearch-im-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/peoplesearch-im/rules/peoplesearch-im-rules.yml
  title: ''
  type: Spectral
  url: rules/peoplesearch-im-rules.yml
- group: design
  href: https://artifacts.apis.io/peoplesearch-im/json-ld/peoplesearch-im-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peoplesearch-im-context.jsonld
- group: design
  href: https://artifacts.apis.io/peoplesearch-im/vocabulary/peoplesearch-im-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peoplesearch-im-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/peoplesearch-im/data-model/peoplesearch-im-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peoplesearch-im-data-model.yml
- group: design
  href: https://artifacts.apis.io/peoplesearch-im/errors/peoplesearch-im-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peoplesearch-im-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peoplesearch-im/conformance/peoplesearch-im-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peoplesearch-im-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peoplesearch-im/llms/peoplesearch-im-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peoplesearch-im-llms.txt
- group: build
  href: https://artifacts.apis.io/peoplesearch-im/mcp/peoplesearch-im-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/peoplesearch-im-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/peoplesearch-im/mcp/peoplesearch-im-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/peoplesearch-im-mcp.yml
- group: agent
  href: https://artifacts.apis.io/peoplesearch-im/well-known/peoplesearch-im-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peoplesearch-im-well-known.yml
- group: other
  href: https://artifacts.apis.io/peoplesearch-im/hosts/peoplesearch-im-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peoplesearch-im-hosts.yml
- group: other
  href: https://artifacts.apis.io/peoplesearch-im/vendors/peoplesearch-im-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peoplesearch-im-vendors.yml
- group: auth
  href: https://artifacts.apis.io/peoplesearch-im/authentication/peoplesearch-im-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peoplesearch-im-authentication.yml
- group: auth
  href: https://artifacts.apis.io/peoplesearch-im/security/peoplesearch-im-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peoplesearch-im-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peoplesearch.im
- group: docs
  title: ''
  type: Documentation
  url: https://peoplesearch.im/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://peoplesearch.im/pricing
- group: company
  title: ''
  type: Blog
  url: https://peoplesearch.im/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peoplesearch.im/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peoplesearch.im/legal/privacy
- group: start
  title: ''
  type: SignUp
  url: https://peoplesearch.im/login?mode=signup
- group: start
  title: ''
  type: Login
  url: https://peoplesearch.im/login
- group: commercial
  href: https://artifacts.apis.io/peoplesearch-im/terms/peoplesearch-im-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/peoplesearch-im-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/peoplesearch-im/privacy/peoplesearch-im-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/peoplesearch-im-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/peoplesearch-im/eligibility/peoplesearch-im-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/peoplesearch-im-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/peoplesearch-im/ai-preferences/peoplesearch-im-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/peoplesearch-im-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/peoplesearch-im/data-license/peoplesearch-im-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/peoplesearch-im-data-license.yml
created: '2026-10-12'
description: PeopleSearch.im is an AI‑powered platform that lets users find professional profiles and verified work email addresses. By entering a name, role, or company, the service returns detailed person data, including contact information, social links, and employment history. It offers email verification, format checking, and reverse lookup tools, with a free starter credit and tiered pricing for pay‑per‑profile usage. The site emphasizes privacy‑friendly data handling and provides documentation, pricing, and a blog for developers and marketers.
finops:
- has_sources: true
  method: derived
  name: PeopleSearch.im Finops
  primary_unit: subscription
  service_category: ''
  slug: peoplesearch-im-finops
  template: false
image: https://peoplesearch.im/opengraph-image
json_schemas:
- name: PeopleFilters
  property_count: 19
  slug: peoplesearch-im-people-filters
jsonld:
- class_count: 1
  name: Peoplesearch Im Context
  property_count: 19
  slug: peoplesearch-im-context
layout: provider
mcp_servers:
- description: Remote MCP server at peoplesearch.im.
  name: PeopleSearch.im MCP Server
  slug: peoplesearch-im-mcp-yml
modified: '2026-10-12'
name: PeopleSearch.im
nav: Providers
network: true
overview: 'PeopleSearch.im publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Credits API, Deliver API, Email API, and 3 more. Tagged areas include Company, People Search, Email Lookup, Artificial Intelligence, and Software-as-a-Service.


  The PeopleSearch.im catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PeopleSearch.im''s developer surface includes support, authentication, documentation, pricing, engineering blog, signup flow, and 28 more developer resources.'
plans:
- name: PeopleSearch.im Plans Pricing
  plan_count: 3
  slug: peoplesearch-im-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: PeopleSearch.im API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: peoplesearch-im-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.36
  coverage:
    artifact_dirs: 33
    catalog_earned: 66.2
    catalog_earned_first_party: 12.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 29.7
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 48.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/peoplesearch-im/peoplesearch-im-2026-11-03T141115.png
security:
- kind: authentication
  name: PeopleSearch.im Authentication
  slug: peoplesearch-im-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PeopleSearch.im Domain Security
  slug: peoplesearch-im-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: peoplesearch-im-reveal-and-fetch-email
  slug: peoplesearch-im-reveal-and-fetch-email
  url: https://artifacts.apis.io/peoplesearch-im/skills/peoplesearch-im-reveal-and-fetch-email.md
slug: peoplesearch-im
tags:
- Company
- People Search
- Email Lookup
- Artificial Intelligence
- Software-as-a-Service
website: https://peoplesearch.im
---
