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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Scalelist Agentic Access
  operation_count: 7
  slug: scalelist-com-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://agents.scalelist.com
  baseurl_source: declared
  description: The Agent API from Scalelist — 6 operation(s) for agent.
  name: Scalelist Agent API
  slug: scalelist-com-agent-api
- baseURL: https://agents.scalelist.com
  baseurl_source: declared
  description: The Zeroclick API from Scalelist — 1 operation(s) for zeroclick.
  name: Scalelist Zeroclick API
  slug: scalelist-com-zeroclick-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/scalelist-com/capabilities/scalelist-com-capability-edges.yml
  title: Scalelist Business Capability Map
  type: CapabilityMap
  url: capabilities/scalelist-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scalelist-com/agentic-access/scalelist-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scalelist-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scalelist-com/plans/scalelist-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scalelist-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scalelist-com/rules/scalelist-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scalelist-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/scalelist-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/scalelist-com/authentication/scalelist-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scalelist-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/scalelist-com/errors/scalelist-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scalelist-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scalelist-com/conformance/scalelist-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scalelist-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scalelist-com/llms/scalelist-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scalelist-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/scalelist-com/well-known/scalelist-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scalelist-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scalelist-com/hosts/scalelist-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scalelist-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scalelist-com/vendors/scalelist-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scalelist-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.scalelist.com/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.scalelist.com
- group: auth
  href: https://artifacts.apis.io/scalelist-com/security/scalelist-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalelist-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scalelist.com/
- group: docs
  title: ''
  type: Documentation
  url: https://scalelist.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.scalelist.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://scalelist.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://scalelist.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scalelist.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scalelist.com/privacy/
created: '2026-11-23'
description: Scalelist provides an AI‑powered lead generation platform that delivers verified business email addresses and mobile numbers. It offers tools such as an email finder, email verifier, lead mobile finder, Chrome extension, and a robust API for developers to integrate lead data into their workflows. The service targets outbound agencies, sales and marketing teams, RevOps, and SaaS resellers, promising high deliverability, low bounce rates, and pay‑per‑verified‑lead pricing.
image: https://scalelist.com/wp-content/uploads/2025/09/logo.png
layout: provider
modified: '2026-11-23'
name: Scalelist
nav: Providers
network: true
overview: 'Scalelist publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Agent API and Zeroclick API. Tagged areas include Lead Generation, Artificial Intelligence, B2B Data, Email Verification, and Software-as-a-Service.


  The Scalelist catalog on APIs.io includes 1 Spectral governance ruleset.


  Scalelist''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Scalelist Plans Pricing
  plan_count: 8
  slug: scalelist-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Scalelist API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: scalelist-com-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.9
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 60.7
    developer_ergonomics: 30.8
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Scalelist Authentication
  slug: scalelist-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Scalelist Domain Security
  slug: scalelist-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: scalelist-com-contact-lookup
  slug: scalelist-com-contact-lookup
  url: https://artifacts.apis.io/scalelist-com/skills/scalelist-com-contact-lookup.md
slug: scalelist-com
tags:
- Lead Generation
- Artificial Intelligence
- B2B Data
- Email Verification
- Software-as-a-Service
website: https://scalelist.com/
---
