---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
  score: 37.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.heista.co/api/v1
  baseurl_source: declared
  description: Credit balance, monthly usage, pricing.
  name: Heista Account API
  slug: heista-co-account-api
- baseURL: https://www.heista.co/api/v1
  baseurl_source: declared
  description: Generate direct-response ad scripts from a structural source + a PowerSource.
  name: Heista Adscript API
  slug: heista-co-adscript-api
- baseURL: https://www.heista.co/api/v1
  baseurl_source: declared
  description: Decode any video ad URL into a beat-by-beat structural breakdown.
  name: Heista Decode API
  slug: heista-co-decode-api
- baseURL: https://www.heista.co/api/v1
  baseurl_source: declared
  description: Upload PDF/DOCX/TXT/MD files for use in PowerSource docs mode.
  name: Heista Files API
  slug: heista-co-files-api
- baseURL: https://www.heista.co/api/v1
  baseurl_source: declared
  description: Free, read-only access to Heista's decoded corpus (hooks, formulas, decoded ads).
  name: Heista Intelligence API
  slug: heista-co-intelligence-api
- baseURL: https://www.heista.co/api/v1
  baseurl_source: declared
  description: Extract 14-section brand intelligence from a URL, internal documents, or both.
  name: Heista Power Source API
  slug: heista-co-powersource-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/heista-co/capabilities/heista-co-capability-edges.yml
  title: Heista Business Capability Map
  type: CapabilityMap
  url: capabilities/heista-co-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/heista-co/plans/heista-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heista-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/heista-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/heista-co/data-model/heista-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heista-co-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.heista.co/trust
- group: design
  href: https://artifacts.apis.io/heista-co/errors/heista-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heista-co-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/heista-co/llms/heista-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heista-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/heista-co/well-known/heista-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heista-co-security.txt
- group: auth
  href: https://artifacts.apis.io/heista-co/well-known/heista-co-heista-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heista-co-heista-security.txt
- group: agent
  href: https://artifacts.apis.io/heista-co/well-known/heista-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heista-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/heista-co/hosts/heista-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heista-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/heista-co/vendors/heista-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heista-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heista.co/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.heista.co/status
- group: start
  title: ''
  type: SignUp
  url: https://www.heista.co/auth/signup
- group: auth
  title: ''
  type: Security
  url: https://www.heista.co/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heista.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.heista.co/pricing
- group: auth
  href: https://artifacts.apis.io/heista-co/security/heista-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/heista-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/heista-co/security/heista-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/heista-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/heista-co/security/heista-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heista-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heista.co/
created: '2026-11-11'
description: Heista is an AI‑powered creative development workspace for agencies and creative teams, enabling idea exploration, concept direction, and production‑ready executions. The platform offers tools for briefs, visual assets, motion, social, and specialist AI models, all in one collaborative environment.
image: https://www.heista.co/heista-social.png
layout: provider
modified: '2026-11-11'
name: Heista
nav: Providers
network: true
overview: 'Heista publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Adscript API, Decode API, and 3 more. Tagged areas include Company, Artificial Intelligence, Creative, Agency, and Workspace.


  Heista''s developer surface includes signup flow, pricing, and 20 more developer resources.'
plans:
- name: Heista Plans Pricing
  plan_count: 3
  slug: heista-co-plans-pricing
random_paper: 13
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.45
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 56.3
    developer_ergonomics: 6.3
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    contracts:
      callable: 85.7
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/heista-co/heista-co-2026-12-08T214216.png
security:
- kind: domain-security
  name: Heista Domain Security
  slug: heista-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Heista Vulnerability Disclosure
  slug: heista-co-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Heista Trust Center
  slug: heista-co-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: heista-co
tags:
- Company
- Artificial Intelligence
- Creative
- Agency
- Workspace
- Platform
website: https://heista.co/
---
