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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: EarlyLore Agentic Access
  operation_count: 3
  slug: earlylore-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://earlylore.com
  baseurl_source: declared
  description: Looks up commercial intelligence for a software product by its domain, including traffic estimates, pricing plans, similar products, customer pain points and landing page design tokens, singly or in b
  name: EarlyLore Intel REST API
  slug: intel-rest-api
- description: A hosted Streamable HTTP MCP server for product search, product dossiers, comparisons, niche pricing benchmarks, creator portfolios, design data and the account workspace. Listing the tools is anonymo
  name: EarlyLore MCP Server
  slug: mcp-server
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/earlylore-com/overlays/earlylore-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/earlylore-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/earlylore-com/agentic-access/earlylore-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/earlylore-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/earlylore-com/rate-limits/earlylore-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/earlylore-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/earlylore-com/plans/earlylore-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/earlylore-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/earlylore-com/rules/earlylore-com-rules.yml
  title: ''
  type: Spectral
  url: rules/earlylore-com-rules.yml
- group: design
  href: https://artifacts.apis.io/earlylore-com/json-ld/earlylore-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/earlylore-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/earlylore-com/vocabulary/earlylore-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/earlylore-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/earlylore-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/earlylore-com/data-model/earlylore-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/earlylore-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/earlylore-com/changelog/earlylore-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/earlylore-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/earlylore-com/conventions/earlylore-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/earlylore-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/earlylore-com/sandbox/earlylore-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/earlylore-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/earlylore-com/security/earlylore-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/earlylore-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/earlylore-com/authentication/earlylore-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/earlylore-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/earlylore-com/lifecycle/earlylore-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/earlylore-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/earlylore-com/errors/earlylore-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/earlylore-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/earlylore-com/conformance/earlylore-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/earlylore-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/earlylore-com/llms/earlylore-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/earlylore-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/earlylore-com/well-known/earlylore-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/earlylore-com-security.txt
- group: agent
  href: https://artifacts.apis.io/earlylore-com/well-known/earlylore-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/earlylore-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/earlylore-com/hosts/earlylore-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/earlylore-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/earlylore-com/integrations/earlylore-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/earlylore-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/earlylore-com/vendors/earlylore-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/earlylore-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/earlylore-com/security/earlylore-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/earlylore-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/earlylore-com/security/earlylore-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earlylore-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://earlylore.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://earlylore.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://earlylore.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://earlylore.com/mcp-quickstart.md
- group: commercial
  title: ''
  type: Pricing
  url: https://earlylore.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://earlylore.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://earlylore.com/sign-in
- group: start
  title: ''
  type: Login
  url: https://earlylore.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://earlylore.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://earlylore.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://earlylore.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://earlylore.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/earlylore
created: '2026-12-25'
description: EarlyLore is a SaaS and AI product research platform for independent builders and product teams. It tracks software products with website traffic estimates, observed pricing, competitors, optional revenue evidence and landing page design data, and runs AI evaluations of product ideas. The data is available through a REST API, a hosted MCP server and public Markdown pages.
image: https://earlylore.com/api/v1/share/page/home?lang=en
json_schemas:
- name: DesignDnaResponse
  property_count: 11
  slug: earlylore-com-design-dna-response
- name: IntelBatchRequest
  property_count: 1
  slug: earlylore-com-intel-batch-request
- name: IntelBatchResponse
  property_count: 4
  slug: earlylore-com-intel-batch-response
- name: IntelDomainResponse
  property_count: 21
  slug: earlylore-com-intel-domain-response
jsonld:
- class_count: 5
  name: Earlylore Com Context
  property_count: 37
  slug: earlylore-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at earlylore.com over HTTP requiring an API key; 13 tools listed.
  name: EarlyLore MCP Server
  slug: com-earlylore-research
modified: '2026-12-25'
name: EarlyLore
nav: Providers
network: true
overview: 'EarlyLore publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Intel REST API, and 1 more. Tagged areas include Company, Competitive Intelligence, Market Research, Software-as-a-Service, and Data Enrichment.


  The EarlyLore catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EarlyLore''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, pricing, engineering blog, and 31 more developer resources.'
plans:
- name: EarlyLore Plans Pricing
  plan_count: 4
  slug: earlylore-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 4
  name: EarlyLore Rate Limits
  slug: earlylore-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: EarlyLore API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: earlylore-com-rules
score:
  band: strong
  composite: 65.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.28
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.5
    developer_ergonomics: 58.1
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EarlyLore Authentication
  slug: earlylore-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EarlyLore Domain Security
  slug: earlylore-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EarlyLore Vulnerability Disclosure
  slug: earlylore-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: earlylore-com-enrich-domains
  slug: earlylore-com-enrich-domains
  url: https://artifacts.apis.io/earlylore-com/skills/earlylore-com-enrich-domains.md
- name: earlylore-product-architect
  slug: earlylore-product-architect
  url: https://artifacts.apis.io/earlylore-com/skills/earlylore-product-architect.md
- name: idea-validation
  slug: idea-validation
  url: https://artifacts.apis.io/earlylore-com/skills/idea-validation.md
- name: startup-signal-check
  slug: startup-signal-check
  url: https://artifacts.apis.io/earlylore-com/skills/startup-signal-check.md
slug: earlylore-com
tags:
- Company
- Competitive Intelligence
- Market Research
- Software-as-a-Service
- Data Enrichment
- Pricing
- Design
- MCP
- AI Agents
website: https://earlylore.com/
---
