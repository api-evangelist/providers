---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Versium Agentic Access
  operation_count: 11
  slug: versium-agentic-access
  summary_line: 11 operations
api_count: 11
apis:
- baseURL: https://api.versium.com/v2/abm
  baseurl_source: declared
  description: Generates an account-based list of contact and company information for additional business people working at companies identified by their business domain. Contract captured from the OpenAPI definitio
  name: Account Based List (ABM) API
  slug: account-based-list-abm-api
- description: The REACH B2C ListGen (Consumer Audience Builder) API creates curated lists of consumers from selected data attributes, with estimate, job and job status/download calls. Documented in prose on the dev
  name: B2C ListGen API
  slug: b2c-listgen-api
- description: The REACH B2B Persona Based API creates curated lists of business contacts from selected data attributes, with estimate, job and job status/download calls. Documented in prose on the developer portal;
  name: B2B Persona Based API
  slug: b2b-persona-based-api
- description: DataPrep APIs perform a series of data cleansing and manipulation actions on inputs and return the results, optionally generating new fields. Documented in prose on the developer portal; no machine-re
  name: DataPrep API
  slug: dataprep-api
- description: The REACH Deduplication API is a suite of REST APIs for uploading lists and running deduplication jobs. Documented in prose on the developer portal; no machine-readable contract is published for it.
  name: Deduplication (DeDupe) API
  slug: deduplication-dedupe-api
- description: Validates email addresses through the Versium REACH API. Documented in prose on the developer portal; no machine-readable contract is published for it.
  name: Email Validation API
  slug: email-validation-api
artifact_total: 18
common:
- group: build
  href: https://artifacts.apis.io/versium/integrations/versium-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/versium-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/versium/agentic-access/versium-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/versium-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/versium/rate-limits/versium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/versium-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/versium/plans/versium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/versium-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/versium/rules/versium-rules.yml
  title: ''
  type: Spectral
  url: rules/versium-rules.yml
- group: design
  href: https://artifacts.apis.io/versium/json-ld/versium-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/versium-context.jsonld
- group: design
  href: https://artifacts.apis.io/versium/vocabulary/versium-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/versium-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/versium/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/versium/data-model/versium-data-model.yml
  title: ''
  type: DataModel
  url: data-model/versium-data-model.yml
- group: operate
  href: https://artifacts.apis.io/versium/changelog/versium-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/versium-changelog.yml
- group: design
  href: https://artifacts.apis.io/versium/conventions/versium-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/versium-conventions.yml
- group: design
  href: https://artifacts.apis.io/versium/conventions/versium-conventions.yml
  title: ''
  type: Conventions
  url: conventions/versium-conventions.yml
- group: design
  href: https://artifacts.apis.io/versium/lifecycle/versium-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/versium-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/versium/errors/versium-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/versium-problem-types.yml
- group: design
  href: https://artifacts.apis.io/versium/conformance/versium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/versium-conformance.yml
- group: other
  href: https://artifacts.apis.io/versium/overlays/versium-account-base-list-abm-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/versium-account-base-list-abm-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/versium/llms/versium-reach-help-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/versium-reach-help-llms.txt
- group: agent
  href: https://artifacts.apis.io/versium/llms/versium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/versium-llms.txt
- group: build
  href: https://artifacts.apis.io/versium/mcp/versium-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/versium-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/versium/well-known/versium-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/versium-well-known.yml
- group: other
  href: https://artifacts.apis.io/versium/hosts/versium-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/versium-hosts.yml
- group: other
  href: https://artifacts.apis.io/versium/vendors/versium-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/versium-vendors.yml
- group: build
  href: https://artifacts.apis.io/versium/packages/versium-packages.yml
  title: ''
  type: Packages
  url: packages/versium-packages.yml
- group: auth
  href: https://artifacts.apis.io/versium/authentication/versium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/versium-authentication.yml
- group: auth
  href: https://artifacts.apis.io/versium/security/versium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/versium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://versium.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://versium.com/apis/
- group: docs
  title: ''
  type: Documentation
  url: https://api-documentation.versium.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-documentation.versium.com/reference/welcome
- group: build
  title: ''
  type: SDKs
  url: https://api-documentation.versium.com/page/software-development-kits
- group: operate
  title: ''
  type: HelpCenter
  url: https://reach-help.versium.com/
- group: operate
  title: ''
  type: Support
  url: https://versium.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://versium.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://versium.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.versium.com/create-account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://versium.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://versium.com/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://versium.com/integrations/
- group: agent
  title: ''
  type: MCPServer
  url: https://versium.com/versium-reach-mcp/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/versiumsocial
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/versium-inc
created: '2026-12-24'
description: 'Versium is a B2B2C identity resolution and data enrichment company whose platform, Versium REACH, is built on a proprietary identity graph. Marketers and developers use it to cleanse, enrich and activate consumer and business data: matching and appending contact, demographic and firmographic attributes, building audiences for omnichannel targeting, and running predictive analytics. Access is offered through the REACH web app, REST APIs, a bulk upload API, SDKs, a Google Sheets add-on, an MCP server and CRM/marketing integrations.'
image: https://i0.wp.com/versium.com/wp-content/uploads/2026/03/Versium-2.0-Website-Image-.webp?fit=800%2C419&ssl=1
json_schemas:
- name: Response
  property_count: 1
  slug: versium-response
jsonld:
- class_count: 2
  name: Versium Context
  property_count: 8
  slug: versium-context
layout: provider
mcp_servers:
- description: ''
  name: Versium MCP Server
  slug: https-versium-com-versium-reach-mcp
modified: '2026-12-24'
name: Versium
nav: Providers
network: true
overview: 'Versium publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account Based List (ABM) API, and 5 more. Tagged areas include Company, Data Enrichment, Identity Resolution, Marketing Data, and B2B Data.


  The Versium catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Versium''s developer surface includes changelog, authentication, documentation, API reference, support, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Versium Plans Pricing
  plan_count: 3
  slug: versium-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Versium Rate Limits
  slug: versium-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Versium API Rules
  rule_count: 47
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 6
  slug: versium-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 53.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.85
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 20.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 52.9
    discoverability: 80.0
    operational_transparency: 33.3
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
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Versium Authentication
  slug: versium-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Versium Domain Security
  slug: versium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: versium-bridge-consumer-and-business-identity
  slug: versium-bridge-consumer-and-business-identity
  url: https://artifacts.apis.io/versium/skills/versium-bridge-consumer-and-business-identity.md
- name: versium-enrich-consumer-contacts
  slug: versium-enrich-consumer-contacts
  url: https://artifacts.apis.io/versium/skills/versium-enrich-consumer-contacts.md
- name: versium-identify-business-accounts
  slug: versium-identify-business-accounts
  url: https://artifacts.apis.io/versium/skills/versium-identify-business-accounts.md
slug: versium
tags:
- Company
- Data Enrichment
- Identity Resolution
- Marketing Data
- B2B Data
- Consumer Data
- Audience Targeting
- MCP
website: https://versium.com/
---
