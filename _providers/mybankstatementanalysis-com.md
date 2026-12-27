---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Bank Statement Analyzer Agentic Access
  operation_count: 5
  slug: mybankstatementanalysis-com-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://mybankstatementanalysis.com
  baseurl_source: declared
  description: The Analyses API from Bank Statement Analyzer — 3 operation(s) for analyses.
  name: Bank Statement Analyzer Analyses API
  slug: mybankstatementanalysis-com-analyses-api
- baseURL: https://mybankstatementanalysis.com
  baseurl_source: declared
  description: The Me API from Bank Statement Analyzer — 1 operation(s) for me.
  name: Bank Statement Analyzer Me API
  slug: mybankstatementanalysis-com-me-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/mybankstatementanalysis-com/capabilities/mybankstatementanalysis-com-capability-edges.yml
  title: Bank Statement Analyzer Business Capability Map
  type: CapabilityMap
  url: capabilities/mybankstatementanalysis-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mybankstatementanalysis-com/agentic-access/mybankstatementanalysis-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mybankstatementanalysis-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mybankstatementanalysis-com/plans/mybankstatementanalysis-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mybankstatementanalysis-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mybankstatementanalysis-com/rules/mybankstatementanalysis-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mybankstatementanalysis-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mybankstatementanalysis-com/json-ld/mybankstatementanalysis-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mybankstatementanalysis-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mybankstatementanalysis-com/vocabulary/mybankstatementanalysis-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mybankstatementanalysis-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mybankstatementanalysis-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mybankstatementanalysis-com/data-model/mybankstatementanalysis-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mybankstatementanalysis-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mybankstatementanalysis.com/security
- group: design
  href: https://artifacts.apis.io/mybankstatementanalysis-com/errors/mybankstatementanalysis-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mybankstatementanalysis-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mybankstatementanalysis-com/conformance/mybankstatementanalysis-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mybankstatementanalysis-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mybankstatementanalysis-com/llms/mybankstatementanalysis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mybankstatementanalysis-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/mybankstatementanalysis-com/well-known/mybankstatementanalysis-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mybankstatementanalysis-com-security.txt
- group: agent
  href: https://artifacts.apis.io/mybankstatementanalysis-com/well-known/mybankstatementanalysis-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mybankstatementanalysis-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mybankstatementanalysis-com/hosts/mybankstatementanalysis-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mybankstatementanalysis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mybankstatementanalysis-com/vendors/mybankstatementanalysis-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mybankstatementanalysis-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://mybankstatementanalysis.com/security
- group: auth
  href: https://artifacts.apis.io/mybankstatementanalysis-com/authentication/mybankstatementanalysis-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mybankstatementanalysis-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mybankstatementanalysis-com/security/mybankstatementanalysis-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mybankstatementanalysis-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mybankstatementanalysis-com/security/mybankstatementanalysis-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mybankstatementanalysis-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mybankstatementanalysis-com/security/mybankstatementanalysis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mybankstatementanalysis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mybankstatementanalysis.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mybankstatementanalysis.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://mybankstatementanalysis.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://mybankstatementanalysis.com/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://mybankstatementanalysis.com/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://mybankstatementanalysis.com/contact
- group: company
  title: ''
  type: Blog
  url: https://mybankstatementanalysis.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mybankstatementanalysis.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mybankstatementanalysis.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mybankstatementanalysis.com/privacy
created: '2026-11-18'
description: Bank Statement Analyzer provides free AI-powered analysis of bank statement PDFs. Users can upload statements without creating an account, and the service categorizes transactions, identifies recurring charges, suggests savings, and offers export to CSV/Excel. The platform supports statements from major banks worldwide, ensures uploaded PDFs are deleted after analysis, and offers a money‑back guarantee for paid reports. It serves individuals, accountants, lenders, and landlords, with a REST API for developers.
image: https://mybankstatementanalysis.com/api/og?title=Bank%20Statement%20Analyzer&subtitle=Free%20AI%20analysis%20online%20%E2%80%94%20upload%20any%20PDF
json_schemas:
- name: AccountResponse
  property_count: 1
  slug: mybankstatementanalysis-com-account-response
- name: AnalysisListResponse
  property_count: 2
  slug: mybankstatementanalysis-com-analysis-list-response
- name: AnalysisResponse
  property_count: 1
  slug: mybankstatementanalysis-com-analysis-response
- name: TransactionListResponse
  property_count: 5
  slug: mybankstatementanalysis-com-transaction-list-response
jsonld:
- class_count: 9
  name: Mybankstatementanalysis Com Context
  property_count: 46
  slug: mybankstatementanalysis-com-context
layout: provider
modified: '2026-11-18'
name: Bank Statement Analyzer
nav: Providers
network: true
overview: 'Bank Statement Analyzer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Analyses API and Me API. Tagged areas include Bank Statement Analysis and Landlords.


  The Bank Statement Analyzer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bank Statement Analyzer''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: Bank Statement Analyzer Plans Pricing
  plan_count: 3
  slug: mybankstatementanalysis-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Bank Statement Analyzer API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: mybankstatementanalysis-com-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 20.4
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.56
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 62.8
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bank Statement Analyzer Authentication
  slug: mybankstatementanalysis-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bank Statement Analyzer Domain Security
  slug: mybankstatementanalysis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bank Statement Analyzer Vulnerability Disclosure
  slug: mybankstatementanalysis-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Bank Statement Analyzer Trust Center
  slug: mybankstatementanalysis-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: mybankstatementanalysis-com-analyze-statements
  slug: mybankstatementanalysis-com-analyze-statements
  url: https://artifacts.apis.io/mybankstatementanalysis-com/skills/mybankstatementanalysis-com-analyze-statements.md
slug: mybankstatementanalysis-com
tags:
- Bank Statement Analysis
- Landlords
website: https://mybankstatementanalysis.com/
---
