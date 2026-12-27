---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Common Elements Agentic Access
  operation_count: 61
  slug: commonelements-com-agentic-access
  summary_line: 61 operations · 6 acting
api_count: 2
apis:
- baseURL: https://commonelements.com/api/v1
  baseurl_source: declared
  description: The Aggregates and compliance API from Common Elements — 2 operation(s) for aggregates and compliance.
  name: Common Elements Aggregates and compliance API
  slug: commonelements-com-aggregates-and-compliance-api
- baseURL: https://commonelements.com/api/v1
  baseurl_source: declared
  description: 'Public record joined to one association: parcels, structures, permits, code enforcement, hazards, insurance, legal, financials, governance and documents. Same request shape for every one, so a client '
  name: Common Elements Association resources API
  slug: commonelements-com-association-resources-api
- baseURL: https://commonelements.com/api/v1
  baseurl_source: declared
  description: The Associations API from Common Elements — 11 operation(s) for associations.
  name: Common Elements Associations API
  slug: commonelements-com-associations-api
- baseURL: https://commonelements.com/api/v1
  baseurl_source: declared
  description: Asynchronous exports for datasets larger than one HTTP response. Request, poll, download a durable artifact with a manifest and a column dictionary beside it — or put it on a schedule and stop asking.
  name: Common Elements Bulk delivery API
  slug: commonelements-com-bulk-delivery-api
- baseURL: https://commonelements.com/api/v1
  baseurl_source: declared
  description: Stream a full dataset as CSV or JSON. Growth plan or higher.
  name: Common Elements Bulk export API
  slug: commonelements-com-bulk-export-api
- baseURL: https://commonelements.com/api/v1
  baseurl_source: declared
  description: What changed, and when. The rest of the API describes the association graph as it stands today; this describes it moving.
  name: Common Elements Change feed API
  slug: commonelements-com-change-feed-api
- baseURL: https://commonelements.com/api/v1
  baseurl_source: declared
  description: The same corpora queried across associations, where the buyer genuinely asks the question that way and an indexed filter exists to answer it.
  name: Common Elements Cross-association collections API
  slug: commonelements-com-cross-association-collections-api
- baseURL: https://commonelements.com/api/v1
  baseurl_source: declared
  description: 'What the platform holds, and what it holds for one association. Start here: the catalog names every resource, the plan it needs, and the caveat that stops an unmatched jurisdiction reading as a clean '
  name: Common Elements Dataset catalog API
  slug: commonelements-com-dataset-catalog-api
- baseURL: https://commonelements.com/api/v1
  baseurl_source: declared
  description: Spec, status, usage, and the data dictionary.
  name: Common Elements Meta API
  slug: commonelements-com-meta-api
- baseURL: https://commonelements.com/api/v1
  baseurl_source: declared
  description: The Professionals and licenses API from Common Elements — 4 operation(s) for professionals and licenses.
  name: Common Elements Professionals and licenses API
  slug: commonelements-com-professionals-and-licenses-api
- baseURL: https://commonelements.com/api/v1
  baseurl_source: declared
  description: The Statutes API from Common Elements — 3 operation(s) for statutes.
  name: Common Elements Statutes API
  slug: commonelements-com-statutes-api
- baseURL: https://commonelements.com/api/v1
  baseurl_source: declared
  description: The Vendors API from Common Elements — 3 operation(s) for vendors.
  name: Common Elements Vendors API
  slug: commonelements-com-vendors-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/commonelements-com/capabilities/commonelements-com-capability-edges.yml
  title: Common Elements Business Capability Map
  type: CapabilityMap
  url: capabilities/commonelements-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/commonelements-com/agentic-access/commonelements-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/commonelements-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/commonelements-com/rate-limits/commonelements-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commonelements-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/commonelements-com/plans/commonelements-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commonelements-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/commonelements-com/rules/commonelements-com-rules.yml
  title: ''
  type: Spectral
  url: rules/commonelements-com-rules.yml
- group: design
  href: https://artifacts.apis.io/commonelements-com/json-ld/commonelements-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/commonelements-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/commonelements-com/vocabulary/commonelements-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/commonelements-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/commonelements-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/commonelements-com/data-model/commonelements-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/commonelements-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/commonelements-com/cli/commonelements-com-cli.yml
  title: ''
  type: CLI
  url: cli/commonelements-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/commonelements-com/changelog/commonelements-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/commonelements-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/commonelements-com/conventions/commonelements-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commonelements-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/commonelements-com/sandbox/commonelements-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/commonelements-com-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://commonelements.com/contact#security
- group: auth
  href: https://artifacts.apis.io/commonelements-com/scopes/commonelements-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/commonelements-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/commonelements-com/lifecycle/commonelements-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/commonelements-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/commonelements-com/lifecycle/commonelements-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/commonelements-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/commonelements-com/errors/commonelements-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/commonelements-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/commonelements-com/conformance/commonelements-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commonelements-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/commonelements-com/overlays/commonelements-com-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/commonelements-com-mcp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/commonelements-com/llms/commonelements-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commonelements-com-llms.txt
- group: build
  href: https://artifacts.apis.io/commonelements-com/mcp/commonelements-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/commonelements-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/commonelements-com/mcp/commonelements-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/commonelements-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/commonelements-com/well-known/commonelements-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/commonelements-com-security.txt
- group: auth
  href: https://artifacts.apis.io/commonelements-com/well-known/commonelements-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/commonelements-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/commonelements-com/well-known/commonelements-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/commonelements-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/commonelements-com/well-known/commonelements-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commonelements-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/commonelements-com/hosts/commonelements-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commonelements-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/commonelements-com/integrations/commonelements-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/commonelements-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/commonelements-com/vendors/commonelements-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commonelements-com-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://commonelements.com/data/management
- group: auth
  href: https://artifacts.apis.io/commonelements-com/authentication/commonelements-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commonelements-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://commonelements.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://commonelements.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://commonelements.com/developers/docs
- group: docs
  title: ''
  type: APIReference
  url: https://commonelements.com/developers/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://commonelements.com/developers/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://commonelements.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://commonelements.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://commonelements.com/signup?source=content
- group: start
  title: ''
  type: Login
  url: https://commonelements.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commonelements.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commonelements.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://commonelements.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://commonelements.com/faq
- group: company
  title: ''
  type: About
  url: https://commonelements.com/about
- group: company
  title: ''
  type: Newsroom
  url: https://commonelements.com/media
- group: operate
  title: ''
  type: StatusPage
  url: https://commonelements.com/developers/status
- group: auth
  href: https://artifacts.apis.io/commonelements-com/security/commonelements-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/commonelements-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/commonelements-com/security/commonelements-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commonelements-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/commonelements-com/terms/commonelements-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commonelements-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commonelements-com/privacy/commonelements-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commonelements-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commonelements-com/eligibility/commonelements-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commonelements-com-eligibility.yml
created: '2026-11-04'
description: 'Common Elements (commonelements.com, "Built in Florida") is an information network and platform for the community association industry: a national registry of 368,000+ HOA, condo and co-op associations with their officers, management companies, governing documents and state law, plus a forum, vendor directory and RFP hub. Its developer API exposes structured association records, an association change feed, lookup and matching, building safety, professional licenses, compliance scanning of governing documents and FEMA flood risk data over REST, with a free evaluation tier and paid commercial tiers.'
image: https://commonelements.com/apple-icon
jsonld:
- class_count: 1
  name: Commonelements Com Context
  property_count: 5
  slug: commonelements-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at commonelements.com over streamable HTTP requiring OAuth; 66 tools listed.
  name: Common Elements MCP server
  slug: com-commonelements-data
modified: '2026-11-04'
name: Common Elements
nav: Providers
network: true
overview: 'Common Elements publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Aggregates and compliance API, Association resources API, Associations API, and 9 more. Tagged areas include Company, HOA, Community Associations, Real Estate, and PropTech.


  The Common Elements catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Common Elements'' developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 46 more developer resources.'
plans:
- name: Common Elements Plans Pricing
  plan_count: 5
  slug: commonelements-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Common Elements Rate Limits
  slug: commonelements-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Common Elements API Rules
  rule_count: 74
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 8
  slug: commonelements-com-rules
scopes:
- name: Common Elements Scopes
  scope_count: 19
  slug: commonelements-com-scopes
  summary_line: 19 scopes
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.83
  coverage:
    artifact_dirs: 36
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 54.3
    contract_governance: 35.6
    contract_quality: 67.9
    developer_ergonomics: 51.7
    discoverability: 88.3
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Common Elements Authentication
  slug: commonelements-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Common Elements Domain Security
  slug: commonelements-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Common Elements Vulnerability Disclosure
  slug: commonelements-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: check-a-statute
  slug: check-a-statute
- name: find-vendors
  slug: find-vendors
- name: research-association
  slug: research-association
- name: run-an-rfp
  slug: run-an-rfp
- name: track-association-changes
  slug: track-association-changes
slug: commonelements-com
tags:
- Company
- HOA
- Community Associations
- Real Estate
- PropTech
- Property Data
- Compliance
- Flood Risk
website: https://commonelements.com/
---
