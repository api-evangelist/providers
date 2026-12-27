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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Biomed MCP Agentic Access
  operation_count: 18
  slug: biomedmcp-com-agentic-access
  summary_line: 18 operations · 9 acting
api_count: 1
apis:
- baseURL: https://biomedmcp.com
  baseurl_source: declared
  description: 'Biomedicine: Clinical trials, drugs, medical literature and compounds.'
  name: Biomed MCP Biomed API
  slug: biomedmcp-com-biomed-api
- baseURL: https://biomedmcp.com
  baseurl_source: declared
  description: 'Feedback: Report problems or ask for new data.'
  name: Biomed MCP Feedback API
  slug: biomedmcp-com-feedback-api
- baseURL: https://biomedmcp.com
  baseurl_source: declared
  description: 'Papers: Academic papers, with authors, abstracts, citations and free full text when it exists.'
  name: Biomed MCP Papers API
  slug: biomedmcp-com-papers-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/biomedmcp-com/agentic-access/biomedmcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/biomedmcp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/biomedmcp-com/plans/biomedmcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/biomedmcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/biomedmcp-com/rules/biomedmcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/biomedmcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/biomedmcp-com/json-ld/biomedmcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/biomedmcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/biomedmcp-com/vocabulary/biomedmcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/biomedmcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/biomedmcp-com/data-model/biomedmcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/biomedmcp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/biomedmcp-com/security/biomedmcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/biomedmcp-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/biomedmcp-com/errors/biomedmcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/biomedmcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/biomedmcp-com/conformance/biomedmcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/biomedmcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/biomedmcp-com/llms/biomedmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/biomedmcp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/biomedmcp-com/well-known/biomedmcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/biomedmcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/biomedmcp-com/well-known/biomedmcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/biomedmcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/biomedmcp-com/well-known/biomedmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/biomedmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/biomedmcp-com/hosts/biomedmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biomedmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/biomedmcp-com/vendors/biomedmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biomedmcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://biomedmcp.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://biomedmcp.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biomedmcp.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://biomedmcp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://biomedmcp.com/connect
- group: auth
  href: https://artifacts.apis.io/biomedmcp-com/authentication/biomedmcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/biomedmcp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/biomedmcp-com/security/biomedmcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/biomedmcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/biomedmcp-com/security/biomedmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biomedmcp-com-domain-security.yml
- group: company
  href: https://biomedmcp.com/
  title: ''
  type: Website
  url: https://biomedmcp.com/?ref=apisio
- group: docs
  title: ''
  type: Documentation
  url: https://biomedmcp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://biomedmcp.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://biomedmcp.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://biomedmcp.com/login?from=nav
- group: start
  title: ''
  type: Login
  url: https://biomedmcp.com/login
created: '2026-12-16'
description: Biomed MCP provides a medical data API and MCP server for AI agents, offering access to journal articles, clinical trial records, US drug labels with warnings, chemical compound data, and academic papers with citations. The service enables AI assistants to retrieve and cite authoritative medical information, supporting use cases in research, healthcare applications, and knowledge‑base augmentation. Free tier includes 1,000 credits per month, with paid options for higher volume.
image: https://biomedmcp.com/icon.png
jsonld:
- class_count: 1
  name: Biomedmcp Com Context
  property_count: 6
  slug: biomedmcp-com-context
layout: provider
modified: '2026-12-16'
name: Biomed MCP
nav: Providers
network: true
overview: 'Biomed MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Biomed API, Feedback API, and Papers API. Tagged areas include Company, Medical, Data, and MCP.


  The Biomed MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Biomed MCP''s developer surface includes engineering blog, getting-started guide, authentication, documentation, API reference, pricing, signup flow, and 22 more developer resources.'
plans:
- name: Biomed MCP Plans Pricing
  plan_count: 6
  slug: biomedmcp-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Biomed MCP API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: biomedmcp-com-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.16
      facet: regulatory
      mean: 12.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.16
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Biomed MCP Authentication
  slug: biomedmcp-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Biomed MCP Domain Security
  slug: biomedmcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Biomed MCP Vulnerability Disclosure
  slug: biomedmcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: biomedmcp-com
tags:
- Company
- Medical
- Data
- MCP
website: https://biomedmcp.com/
---
