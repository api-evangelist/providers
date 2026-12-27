---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Amacunia Agentic Access
  operation_count: 77
  slug: amacunia-fr-agentic-access
  summary_line: 77 operations · 1 acting
api_count: 13
apis:
- description: Deadline Rules is a free Amacunia MCP server that computes legal deadlines from the rule alone (the US MCS-150 biennial update deadline, the French insolvency claim filing deadline and the French cred
  name: Deadline Rules
  slug: deadline-rules
- baseURL: https://filing-deadlines.amacunia.fr
  baseurl_source: declared
  description: The 10-k API from Amacunia, for 10-k.
  name: Amacunia 10 K API
  slug: amacunia-fr-10-k-api
- baseURL: https://filing-deadlines.amacunia.fr
  baseurl_source: declared
  description: The 10-q API from Amacunia, for 10-q.
  name: Amacunia 10 Q API
  slug: amacunia-fr-10-q-api
- baseURL: https://filing-deadlines.amacunia.fr
  baseurl_source: declared
  description: The 11-k API from Amacunia, for 11-k.
  name: Amacunia 11 K API
  slug: amacunia-fr-11-k-api
- baseURL: https://filing-deadlines.amacunia.fr
  baseurl_source: declared
  description: The 20-f API from Amacunia, for 20-f.
  name: Amacunia 20 F API
  slug: amacunia-fr-20-f-api
- baseURL: https://filing-deadlines.amacunia.fr
  baseurl_source: declared
  description: The 8-k API from Amacunia, for 8-k.
  name: Amacunia 8 K API
  slug: amacunia-fr-8-k-api
- baseURL: https://disasters.amacunia.fr
  baseurl_source: declared
  description: The fema API from Amacunia, for fema.
  name: Amacunia Fema API
  slug: amacunia-fr-fema-api
- baseURL: https://filing-deadlines.amacunia.fr
  baseurl_source: declared
  description: The filing-calendar API from Amacunia, for filing-calendar.
  name: Amacunia Filing Calendar API
  slug: amacunia-fr-filing-calendar-api
- baseURL: https://filing-deadlines.amacunia.fr
  baseurl_source: declared
  description: The filing-status API from Amacunia, for filing-status.
  name: Amacunia Filing Status API
  slug: amacunia-fr-filing-status-api
- baseURL: https://filing-deadlines.amacunia.fr
  baseurl_source: declared
  description: The form-3 API from Amacunia, for form-3.
  name: Amacunia Form 3 API
  slug: amacunia-fr-form-3-api
- baseURL: https://filing-deadlines.amacunia.fr
  baseurl_source: declared
  description: The form-4 API from Amacunia, for form-4.
  name: Amacunia Form 4 API
  slug: amacunia-fr-form-4-api
- baseURL: https://filing-deadlines.amacunia.fr
  baseurl_source: declared
  description: The form-5 API from Amacunia, for form-5.
  name: Amacunia Form 5 API
  slug: amacunia-fr-form-5-api
- baseURL: https://filing-deadlines.amacunia.fr
  baseurl_source: declared
  description: The issuer-profile API from Amacunia, for issuer-profile.
  name: Amacunia Issuer Profile API
  slug: amacunia-fr-issuer-profile-api
- baseURL: https://revalidation.amacunia.fr
  baseurl_source: declared
  description: The medicare API from Amacunia, for medicare.
  name: Amacunia Medicare API
  slug: amacunia-fr-medicare-api
- baseURL: https://filing-deadlines.amacunia.fr
  baseurl_source: declared
  description: The schedule-13d API from Amacunia, for schedule-13d.
  name: Amacunia Schedule 13d API
  slug: amacunia-fr-schedule-13d-api
- baseURL: https://filing-deadlines.amacunia.fr
  baseurl_source: declared
  description: The schedule-13g API from Amacunia, for schedule-13g.
  name: Amacunia Schedule 13g API
  slug: amacunia-fr-schedule-13g-api
- baseURL: https://filing-deadlines.amacunia.fr
  baseurl_source: declared
  description: The Watch API from Amacunia, for watch.
  name: Amacunia Watch API
  slug: amacunia-fr-watch-api
- baseURL: https://mcs150.amacunia.fr
  baseurl_source: declared
  description: The Exemple API from Amacunia, for exemple.
  name: Amacunia Exemple API
  slug: amacunia-fr-exemple-api
- baseURL: https://catnat.amacunia.fr
  baseurl_source: declared
  description: The france API from Amacunia, for france.
  name: Amacunia France API
  slug: amacunia-fr-france-api
- baseURL: https://mcs150.amacunia.fr
  baseurl_source: declared
  description: The Health API from Amacunia, for health.
  name: Amacunia Health API
  slug: amacunia-fr-health-api
- baseURL: https://mcs150.amacunia.fr
  baseurl_source: declared
  description: The Llms.txt API from Amacunia, for llms.txt.
  name: Amacunia Llms.txt API
  slug: amacunia-fr-llms-txt-api
- baseURL: https://carrier-history.amacunia.fr
  baseurl_source: declared
  description: The united-states API from Amacunia, for united-states.
  name: Amacunia United States API
  slug: amacunia-fr-united-states-api
- baseURL: https://mcs150.amacunia.fr
  baseurl_source: declared
  description: The usdot API from Amacunia, for usdot.
  name: Amacunia Usdot API
  slug: amacunia-fr-usdot-api
artifact_total: 35
common:
- group: agent
  href: https://artifacts.apis.io/amacunia-fr/agentic-access/amacunia-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amacunia-fr-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/amacunia-fr/rate-limits/amacunia-fr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amacunia-fr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amacunia-fr/plans/amacunia-fr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amacunia-fr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/amacunia-fr/rules/amacunia-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/amacunia-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/amacunia-fr/json-ld/amacunia-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amacunia-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/amacunia-fr/vocabulary/amacunia-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amacunia-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amacunia-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amacunia-fr/data-model/amacunia-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amacunia-fr-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amacunia-fr/changelog/amacunia-fr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amacunia-fr-changelog.yml
- group: design
  href: https://artifacts.apis.io/amacunia-fr/conventions/amacunia-fr-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amacunia-fr-conventions.yml
- group: design
  href: https://artifacts.apis.io/amacunia-fr/conventions/amacunia-fr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amacunia-fr-conventions.yml
- group: start
  href: https://artifacts.apis.io/amacunia-fr/sandbox/amacunia-fr-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/amacunia-fr-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/amacunia-fr/security/amacunia-fr-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/amacunia-fr-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/amacunia-fr/lifecycle/amacunia-fr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amacunia-fr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amacunia-fr/errors/amacunia-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amacunia-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amacunia-fr/conformance/amacunia-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amacunia-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amacunia-fr/llms/amacunia-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amacunia-fr-llms.txt
- group: build
  href: https://artifacts.apis.io/amacunia-fr/mcp/amacunia-fr-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/amacunia-fr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amacunia-fr/mcp/amacunia-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amacunia-fr-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amacunia-fr/well-known/amacunia-fr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amacunia-fr-security.txt
- group: auth
  href: https://artifacts.apis.io/amacunia-fr/well-known/amacunia-fr-revalidation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amacunia-fr-revalidation-security.txt
- group: auth
  href: https://artifacts.apis.io/amacunia-fr/well-known/amacunia-fr-npdes-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amacunia-fr-npdes-security.txt
- group: auth
  href: https://artifacts.apis.io/amacunia-fr/well-known/amacunia-fr-mcs150-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amacunia-fr-mcs150-security.txt
- group: auth
  href: https://artifacts.apis.io/amacunia-fr/well-known/amacunia-fr-filing-deadlines-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amacunia-fr-filing-deadlines-security.txt
- group: auth
  href: https://artifacts.apis.io/amacunia-fr/well-known/amacunia-fr-disasters-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amacunia-fr-disasters-security.txt
- group: auth
  href: https://artifacts.apis.io/amacunia-fr/well-known/amacunia-fr-creances-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amacunia-fr-creances-security.txt
- group: auth
  href: https://artifacts.apis.io/amacunia-fr/well-known/amacunia-fr-clia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amacunia-fr-clia-security.txt
- group: auth
  href: https://artifacts.apis.io/amacunia-fr/well-known/amacunia-fr-catnat-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amacunia-fr-catnat-security.txt
- group: auth
  href: https://artifacts.apis.io/amacunia-fr/well-known/amacunia-fr-carrier-history-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amacunia-fr-carrier-history-security.txt
- group: auth
  href: https://artifacts.apis.io/amacunia-fr/well-known/amacunia-fr-authority-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amacunia-fr-authority-security.txt
- group: agent
  href: https://artifacts.apis.io/amacunia-fr/well-known/amacunia-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amacunia-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/amacunia-fr/hosts/amacunia-fr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/amacunia-fr-hosts.yml
- group: build
  href: https://artifacts.apis.io/amacunia-fr/integrations/amacunia-fr-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/amacunia-fr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amacunia-fr/vendors/amacunia-fr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/amacunia-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/amacunia-fr/authentication/amacunia-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amacunia-fr-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://amacunia.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://amacunia.fr/use/
- group: start
  title: ''
  type: GettingStarted
  url: https://amacunia.fr/use/
- group: docs
  title: How we verify
  type: Documentation
  url: https://amacunia.fr/how-we-verify/
- group: commercial
  title: ''
  type: Pricing
  url: https://amacunia.fr/use/
- group: operate
  title: ''
  type: Support
  url: https://amacunia.fr/deadline-rules/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amacunia.fr/deadline-rules/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcs150.amacunia.fr/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Amacunia
- group: other
  title: ''
  type: APICatalog
  url: https://amacunia.fr/.well-known/api-catalog
- group: build
  title: ''
  type: Integrations
  url: https://openany.si/vendor/amacunia/
- group: auth
  href: https://artifacts.apis.io/amacunia-fr/security/amacunia-fr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amacunia-fr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amacunia-fr/security/amacunia-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amacunia-fr-domain-security.yml
created: '2026-12-24'
description: Amacunia is an independent publisher based in France that works out legal and regulatory deadlines from official public records. Each answer is a deadline read from an official record or computed from the rule, returned with the rule, its official source and the date it was checked. It publishes HTTP APIs that are also remote MCP servers, covering the United States (SEC filings, FMCSA motor carrier compliance, Medicare revalidation, CLIA certificates, NPDES permits, FEMA and IRS disaster deadlines) and France (BODACC insolvency claims and creditor objections, CatNat natural-disaster claims, Anses pesticide authorizations, condominium syndic mandates). Calls are paid per call with x402 (USDC on Base) with no account or API key, each service serves a free sample, and the services are also sold through the OpenAny marketplace.
image: https://amacunia.fr/icon.png
jsonld:
- class_count: 2
  name: Amacunia Fr Context
  property_count: 6
  slug: amacunia-fr-context
layout: provider
mcp_servers:
- description: Remote MCP server at filing-deadlines.amacunia.fr; 52 tools listed.
  name: Amacunia MCP servers
  slug: amacunia-mcp-servers
modified: '2026-12-24'
name: Amacunia
nav: Providers
network: true
overview: 'Amacunia publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including 10 K API, 10 Q API, 11 K API, and 20 more. Tagged areas include Company, Legal Deadlines, Compliance, Regulatory Data, and Government Data.


  The Amacunia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Amacunia''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, pricing, support, and 41 more developer resources.'
plans:
- name: Amacunia Plans Pricing
  plan_count: 14
  slug: amacunia-fr-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: Amacunia Rate Limits
  slug: amacunia-fr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Amacunia API Rules
  rule_count: 63
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 9
  slug: amacunia-fr-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.14
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 20.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 60.9
    developer_ergonomics: 51.2
    discoverability: 90.0
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 13.6
      total: 22
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Amacunia Authentication
  slug: amacunia-fr-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Amacunia Domain Security
  slug: amacunia-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amacunia Vulnerability Disclosure
  slug: amacunia-fr-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: amacunia-fr-french-creditor-deadlines
  slug: amacunia-fr-french-creditor-deadlines
  url: https://artifacts.apis.io/amacunia-fr/skills/amacunia-fr-french-creditor-deadlines.md
- name: amacunia-fr-us-carrier-compliance-deadlines
  slug: amacunia-fr-us-carrier-compliance-deadlines
  url: https://artifacts.apis.io/amacunia-fr/skills/amacunia-fr-us-carrier-compliance-deadlines.md
- name: amacunia-fr-watch-company-filing-deadlines
  slug: amacunia-fr-watch-company-filing-deadlines
  url: https://artifacts.apis.io/amacunia-fr/skills/amacunia-fr-watch-company-filing-deadlines.md
slug: amacunia-fr
tags:
- Company
- Legal Deadlines
- Compliance
- Regulatory Data
- Government Data
- MCP
- x402
- Agentic Payments
- France
- United States
website: https://amacunia.fr/
---
