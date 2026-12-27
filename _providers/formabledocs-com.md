---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Formable Agentic Access
  operation_count: 17
  slug: formabledocs-com-agentic-access
  summary_line: 17 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.formabledocs.com/v1
  baseurl_source: declared
  description: Retrieve usage information.
  name: Formable Billing API
  slug: formabledocs-com-billing-api
- baseURL: https://api.formabledocs.com/v1
  baseurl_source: declared
  description: Service health checks.
  name: Formable Health API
  slug: formabledocs-com-health-api
- baseURL: https://api.formabledocs.com/v1
  baseurl_source: declared
  description: Create and manage collaborative redline negotiations.
  name: Formable Redlining API
  slug: formabledocs-com-redlining-api
- baseURL: https://api.formabledocs.com/v1
  baseurl_source: declared
  description: Send documents for e-signature and retrieve signed results.
  name: Formable Signature Requests API
  slug: formabledocs-com-signature-requests-api
- baseURL: https://api.formabledocs.com/v1
  baseurl_source: declared
  description: Upload documents and generate editor URLs.
  name: Formable Templates API
  slug: formabledocs-com-templates-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/formabledocs-com/agentic-access/formabledocs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/formabledocs-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/formabledocs-com/rules/formabledocs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/formabledocs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/formabledocs-com/vocabulary/formabledocs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formabledocs-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/formabledocs-com/errors/formabledocs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/formabledocs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/formabledocs-com/conformance/formabledocs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formabledocs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formabledocs-com/llms/formabledocs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formabledocs-com-llms.txt
- group: other
  href: https://artifacts.apis.io/formabledocs-com/a2a/formabledocs-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/formabledocs-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/formabledocs-com/hosts/formabledocs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formabledocs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/formabledocs-com/vendors/formabledocs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formabledocs-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.formabledocs.com/security
- group: start
  title: ''
  type: Login
  url: https://www.formabledocs.com/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.formabledocs.com/developers
- group: auth
  href: https://artifacts.apis.io/formabledocs-com/authentication/formabledocs-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formabledocs-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/formabledocs-com/security/formabledocs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formabledocs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formabledocs.com
- group: docs
  title: ''
  type: Documentation
  url: https://formabledocs.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://docs.formabledocs.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.formabledocs.com/signup
- group: operate
  title: ''
  type: Support
  url: https://www.formabledocs.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.formabledocs.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.formabledocs.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.formabledocs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.formabledocs.com/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.formabledocs.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.formabledocs.com/.well-known/skills/index.json
created: '2026-12-06'
description: Formable provides an e‑signature platform that lets teams draft, redline, and sign contracts within a single workflow. Their API enables embedding signing flows, managing templates, tracking audit trails, and integrating AI‑driven contract review. Developers can use REST endpoints to create signature requests, retrieve document status, and handle webhooks for real‑time updates. The service supports multiple languages and offers SDKs, pricing tiers, and extensive documentation for building e‑signature features into applications.
image: https://www.formabledocs.com/assets/icons/temp-app-preview.png
layout: provider
modified: '2026-12-06'
name: Formable
nav: Providers
network: true
overview: 'Formable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Billing API, Health API, Redlining API, and 2 more. Tagged areas include Company, E-Signature, Contracts, and Integration.


  The Formable catalog on APIs.io includes 1 Spectral governance ruleset.


  Formable''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 18 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Formable API Rules
  rule_count: 53
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 4
  slug: formabledocs-com-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 43.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.44
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 54.1
    developer_ergonomics: 62.1
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/formabledocs-com/formabledocs-com-2026-12-08T210447.png
security:
- kind: authentication
  name: Formable Authentication
  slug: formabledocs-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Formable Domain Security
  slug: formabledocs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: formabledocs-com
tags:
- Company
- E-Signature
- Contracts
- Integration
website: https://formabledocs.com
---
