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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Evaboot Agentic Access
  operation_count: 22
  slug: evaboot-com-agentic-access
  summary_line: 22 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.evaboot.com
  baseurl_source: declared
  description: Account and quota management operations
  name: Evaboot Account API
  slug: evaboot-com-account-api
- baseURL: https://api.evaboot.com
  baseurl_source: declared
  description: Operations for finding email addresses
  name: Evaboot Email Finder API
  slug: evaboot-com-email-finder-api
- baseURL: https://api.evaboot.com
  baseurl_source: declared
  description: Operations for verifying email addresses
  name: Evaboot Email Verifier API
  slug: evaboot-com-email-verifier-api
- baseURL: https://api.evaboot.com
  baseurl_source: declared
  description: Operations for extracting profiles from LinkedIn
  name: Evaboot LinkedIn Extraction API
  slug: evaboot-com-linkedin-extraction-api
- baseURL: https://api.evaboot.com
  baseurl_source: declared
  description: Generate Sales Navigator search URLs from natural language
  name: Evaboot Search Builder API
  slug: evaboot-com-search-builder-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/evaboot-com/capabilities/evaboot-com-capability-edges.yml
  title: Evaboot Business Capability Map
  type: CapabilityMap
  url: capabilities/evaboot-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/evaboot-com/agentic-access/evaboot-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evaboot-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/evaboot-com/plans/evaboot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evaboot-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/evaboot-com/rules/evaboot-com-rules.yml
  title: ''
  type: Spectral
  url: rules/evaboot-com-rules.yml
- group: design
  href: https://artifacts.apis.io/evaboot-com/json-ld/evaboot-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/evaboot-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/evaboot-com/vocabulary/evaboot-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/evaboot-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/evaboot-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/evaboot-com/data-model/evaboot-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evaboot-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/evaboot-com/authentication/evaboot-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evaboot-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/evaboot-com/errors/evaboot-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evaboot-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evaboot-com/conformance/evaboot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evaboot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/evaboot-com/llms/evaboot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evaboot-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/evaboot-com/mcp/evaboot-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/evaboot-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/evaboot-com/well-known/evaboot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evaboot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/evaboot-com/hosts/evaboot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evaboot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/evaboot-com/vendors/evaboot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evaboot-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evaboot.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.evaboot.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evaboot.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evaboot-labs
- group: auth
  href: https://artifacts.apis.io/evaboot-com/security/evaboot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evaboot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evaboot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://evaboot.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://evaboot.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://evaboot.com/api
- group: company
  title: ''
  type: Blog
  url: https://evaboot.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://evaboot.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dash.evaboot.com/accounts/signup/
- group: commercial
  href: https://artifacts.apis.io/evaboot-com/terms/evaboot-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evaboot-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evaboot-com/privacy/evaboot-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evaboot-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evaboot-com/eligibility/evaboot-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evaboot-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evaboot-com/ai-preferences/evaboot-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evaboot-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evaboot-com/data-license/evaboot-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evaboot-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/evaboot-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/prospecting-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/c-suite-list-builder
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/no-code-lead-generation
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-driven-lead-scoring
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/unlimited-leads-system
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-sales-follow-up
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/openai-decisions-vs-jev
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-sdr-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-lead-finder
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/firmographic-icp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-prospecting-team
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/outbound-agent-scorecard
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-sdr-project
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/lookalike-prospect-list
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-call-prep-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/daily-lead-pipeline
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/cold-outreach-prompts
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-sdr-cost-model
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-bdr-pilot
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-lead-enrichment
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-abm-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-account-research-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-linkedin-connection-notes
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-cold-email-writer
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-prospecting-brief
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/ai-bdr-reply-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/staffing-client-finder
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/msp-prospect-finder
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/intent-signal-scorer
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/startup-finder
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/mcp-vs-api-prospecting
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/buying-signals-prospect-list
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/n8n-linkedin-crm-sync
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/evaboot-labs/b2b-list-freshness-check
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://evaboot.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.evaboot.com/openapi.json
  - status: null
    url: https://dash.evaboot.com/openapi.json
  - status: 401
    url: https://api.evaboot.com/mcp
  - status: 401
    url: https://dash.evaboot.com/mcp
  - status: 401
    url: https://docs.evaboot.com/mcp
  - status: 200
    url: https://evaboot.com/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: Evaboot is a LinkedIn Sales Navigator scraping and data cleaning tool that exports clean leads with verified emails. It offers a Chrome extension and web tools to find and verify professional emails, build LinkedIn searches, and export leads. Pricing ranges from free tools to paid plans from $9 to $299 per month. Founded in 2021, Evaboot helps sales and marketing teams streamline lead generation and data enrichment.
image: https://evaboot.com/logos/evaboot/evaboot.webp
json_schemas:
- name: EmailFinderJobOut
  property_count: 10
  slug: evaboot-com-email-finder-job-out
- name: EmailValidationJobInProgressOut
  property_count: 5
  slug: evaboot-com-email-validation-job-in-progress-out
- name: EmailValidationJobIn
  property_count: 5
  slug: evaboot-com-email-validation-job-in
- name: EmailValidationJobOut
  property_count: 9
  slug: evaboot-com-email-validation-job-out
- name: EmailValidationJobSummaryOut
  property_count: 8
  slug: evaboot-com-email-validation-job-summary-out
- name: EmailValidationOut
  property_count: 3
  slug: evaboot-com-email-validation-out
- name: ExtractionCreateOut
  property_count: 6
  slug: evaboot-com-extraction-create-out
- name: ExtractionDetailOut
  property_count: 15
  slug: evaboot-com-extraction-detail-out
- name: LinkedInSessionIn
  property_count: 4
  slug: evaboot-com-linked-in-session-in
- name: LinkedInSessionOut
  property_count: 2
  slug: evaboot-com-linked-in-session-out
- name: QuotaOut
  property_count: 2
  slug: evaboot-com-quota-out
- name: RecurringExportCreateOut
  property_count: 13
  slug: evaboot-com-recurring-export-create-out
- name: RecurringExportOut
  property_count: 12
  slug: evaboot-com-recurring-export-out
- name: SearchBuilderIn
  property_count: 2
  slug: evaboot-com-search-builder-in
- name: SearchBuilderOut
  property_count: 3
  slug: evaboot-com-search-builder-out
- name: SingleEmailJobDeferredOut
  property_count: 4
  slug: evaboot-com-single-email-job-deferred-out
- name: UrlExtractionCreateIn
  property_count: 5
  slug: evaboot-com-url-extraction-create-in
jsonld:
- class_count: 44
  name: Evaboot Com Context
  property_count: 86
  slug: evaboot-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.evaboot.com.
  name: Evaboot MCP Server
  slug: evaboot-com-mcp-yml
modified: '2026-11-07'
name: Evaboot
nav: Providers
network: true
overview: 'Evaboot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Email Finder API, Email Verifier API, and 2 more. Tagged areas include Lead Generation, Sales, Data Cleaning, Email Verification, and Chrome Extension.


  The Evaboot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Evaboot''s developer surface includes authentication, support, documentation, API reference, getting-started guide, engineering blog, pricing, and 62 more developer resources.'
plans:
- name: Evaboot Plans Pricing
  plan_count: 2
  slug: evaboot-com-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Evaboot API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 5
  slug: evaboot-com-rules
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
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 54.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.71
  coverage:
    artifact_dirs: 38
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 52.8
    discoverability: 85.0
    operational_transparency: 4.8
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
      total: 5
    mcp: first-party
    skills: unknown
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
    score: 38.9
security:
- kind: authentication
  name: Evaboot Authentication
  slug: evaboot-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Evaboot Domain Security
  slug: evaboot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: email-finder
  slug: evaboot-com-email-finder
  url: https://artifacts.apis.io/evaboot-com/skills/evaboot-com-email-finder.md
- name: extractions
  slug: evaboot-com-extractions
  url: https://artifacts.apis.io/evaboot-com/skills/evaboot-com-extractions.md
- name: recurring-exports
  slug: evaboot-com-recurring-exports
  url: https://artifacts.apis.io/evaboot-com/skills/evaboot-com-recurring-exports.md
slug: evaboot-com
tags:
- Lead Generation
- Sales
- Data Cleaning
- Email Verification
- Chrome Extension
website: https://evaboot.com/
---
