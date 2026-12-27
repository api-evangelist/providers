---
access_model:
  confidence: high
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: OfferMagnet Agentic Access
  operation_count: 4
  slug: offermagnet-io-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, no auth) exposing search_jobs, get_job, check_visa_sponsorship, job_market_stats and apply_with_offermagnet over the same live job index as the JSON API.
  name: OfferMagnet MCP Server
  slug: offermagnet-mcp-server
- baseURL: https://offermagnet.io
  baseurl_source: declared
  description: The Jobs API from OfferMagnet, for jobs.
  name: OfferMagnet Jobs API
  slug: offermagnet-io-jobs-api
- baseURL: https://offermagnet.io
  baseurl_source: declared
  description: The Stats API from OfferMagnet, for stats.
  name: OfferMagnet Stats API
  slug: offermagnet-io-stats-api
- baseURL: https://offermagnet.io
  baseurl_source: declared
  description: The Visa Check API from OfferMagnet, for visa check.
  name: OfferMagnet Visa Check API
  slug: offermagnet-io-visa-check-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/offermagnet-io/agentic-access/offermagnet-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/offermagnet-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/offermagnet-io/rate-limits/offermagnet-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/offermagnet-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/offermagnet-io/plans/offermagnet-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/offermagnet-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/offermagnet-io/rules/offermagnet-io-rules.yml
  title: ''
  type: Spectral
  url: rules/offermagnet-io-rules.yml
- group: design
  href: https://artifacts.apis.io/offermagnet-io/json-ld/offermagnet-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/offermagnet-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/offermagnet-io/vocabulary/offermagnet-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/offermagnet-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/offermagnet-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/offermagnet-io/data-model/offermagnet-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/offermagnet-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/offermagnet-io/conventions/offermagnet-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/offermagnet-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/offermagnet-io/authentication/offermagnet-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/offermagnet-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/offermagnet-io/lifecycle/offermagnet-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/offermagnet-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/offermagnet-io/errors/offermagnet-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/offermagnet-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/offermagnet-io/conformance/offermagnet-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/offermagnet-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/offermagnet-io/llms/offermagnet-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/offermagnet-io-llms.txt
- group: other
  href: https://artifacts.apis.io/offermagnet-io/hosts/offermagnet-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/offermagnet-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/offermagnet-io/integrations/offermagnet-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/offermagnet-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/offermagnet-io/vendors/offermagnet-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/offermagnet-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/offermagnet-io/security/offermagnet-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offermagnet-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://offermagnet.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://offermagnet.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://offermagnet.io/developers
- group: company
  title: ''
  type: Blog
  url: https://offermagnet.io/blog
- group: operate
  title: ''
  type: Support
  url: https://offermagnet.io/support
- group: start
  title: ''
  type: Login
  url: https://offermagnet.io/login
- group: start
  title: ''
  type: SignUp
  url: https://offermagnet.io/login?next=/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://offermagnet.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://offermagnet.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://offermagnet.io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://offermagnet.io/privacy
created: '2026-12-25'
description: OfferMagnet is a job-search service published by LIMED that reads company careers pages and public job boards daily across the United States, France, Spain and remote roles, matches postings to a resume, tailors the resume for each job without inventing experience, and applies on the person's behalf. For AI agents and developers it offers a free, keyless, read-only Jobs API and a remote MCP server for searching live postings, reading full posting text, checking whether a posting sponsors visas (with the quoted sentence), and pulling live market counts.
image: https://offermagnet.io/icon.png
json_schemas:
- name: Job
  property_count: 13
  slug: offermagnet-io-job
jsonld:
- class_count: 1
  name: Offermagnet Io Context
  property_count: 13
  slug: offermagnet-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at offermagnet.io over streamable HTTP; 5 tools listed.
  name: OfferMagnet MCP Server
  slug: offermagnet
modified: '2026-12-25'
name: OfferMagnet
nav: Providers
network: true
overview: 'OfferMagnet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Jobs API, Stats API, Visa Check API, and 1 more. Tagged areas include Company, Job, Job Search, Recruiting, and Visa Sponsorship.


  The OfferMagnet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OfferMagnet''s developer surface includes authentication, documentation, engineering blog, support, signup flow, pricing, and 23 more developer resources.'
plans:
- name: OfferMagnet Plans Pricing
  plan_count: 3
  slug: offermagnet-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: OfferMagnet Rate Limits
  slug: offermagnet-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: OfferMagnet API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: offermagnet-io-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 15.1
      score: 22.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.91
  coverage:
    artifact_dirs: 25
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OfferMagnet Authentication
  slug: offermagnet-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OfferMagnet Domain Security
  slug: offermagnet-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: find-visa-sponsoring-jobs
  slug: offermagnet-io-find-visa-sponsoring-jobs
  url: https://artifacts.apis.io/offermagnet-io/skills/offermagnet-io-find-visa-sponsoring-jobs.md
- name: job-market-snapshot
  slug: offermagnet-io-job-market-snapshot
  url: https://artifacts.apis.io/offermagnet-io/skills/offermagnet-io-job-market-snapshot.md
slug: offermagnet-io
tags:
- Company
- Job
- Job Search
- Recruiting
- Visa Sponsorship
- MCP
- Careers
- Artificial Intelligence
website: https://offermagnet.io/
---
