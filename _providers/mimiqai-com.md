---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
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
api_count: 2
apis:
- description: API for Mimiq AI platform, documented at the Guides page.
  name: Mimiq AI API
  slug: mimiq-ai-api
- baseURL: https://mcp.mimiqai.com
  baseurl_source: declared
  description: 'Mimiq AI API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Mimiq AI API
  slug: mimiqai-com-api
artifact_total: 7
common:
- group: docs
  title: ''
  type: Documentation
  url: https://www.mimiqai.com/guides
- group: commercial
  href: https://artifacts.apis.io/mimiqai-com/plans/mimiqai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mimiqai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mimiqai-com/rules/mimiqai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mimiqai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mimiqai-com/vocabulary/mimiqai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mimiqai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mimiqai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.mimiqai.com/trust
- group: design
  href: https://artifacts.apis.io/mimiqai-com/conformance/mimiqai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mimiqai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mimiqai-com/llms/mimiqai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mimiqai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mimiqai-com/well-known/mimiqai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mimiqai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mimiqai-com/hosts/mimiqai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mimiqai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mimiqai-com/vendors/mimiqai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mimiqai-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.mimiqai.com/signup-flow-testing
- group: auth
  title: ''
  type: Security
  url: https://www.mimiqai.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mimiqai.com/onboarding-flow-testing
- group: auth
  href: https://artifacts.apis.io/mimiqai-com/security/mimiqai-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mimiqai-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mimiqai-com/security/mimiqai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mimiqai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mimiqai-com/security/mimiqai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mimiqai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mimiqai.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mimiqai.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mimiqai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mimiqai.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.mimiqai.com/support
coverage:
  detail: GraphQL endpoint https://api.mimiqai.com/graphql returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://api.mimiqai.com/graphql
  reason: auth-required
  state: gated
created: '2026-11-18'
description: 'Mimiq sends simulated visitors through every change to your product, from landing page to signup and first use, and shows where a stranger gets stuck and why, before you merge. It is AI user testing for web apps: each agent acts as one of your users in a real browser, with a task in plain words and no test scripts. Run it on every preview deploy, from your coding agent, or on any link.'
image: https://www.mimiqai.com/og-image.png?v=3
layout: provider
modified: '2026-11-18'
name: Mimiq AI
nav: Providers
network: true
overview: 'Mimiq AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Testing, Web, Analytics, and Automation.


  The Mimiq AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Mimiq AI''s developer surface includes documentation, signup flow, getting-started guide, pricing, support, and 17 more developer resources.'
plans:
- name: Mimiq AI Plans Pricing
  plan_count: 5
  slug: mimiqai-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Mimiq AI API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: mimiqai-com-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    base: 34.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.51
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 31.9
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mimiq AI Domain Security
  slug: mimiqai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mimiq AI Vulnerability Disclosure
  slug: mimiqai-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Mimiq AI Trust Center
  slug: mimiqai-com-trust-center
  summary_line: GDPR
slug: mimiqai-com
tags:
- Artificial Intelligence
- Testing
- Web
- Analytics
- Automation
- Company
website: https://www.mimiqai.com/
---
