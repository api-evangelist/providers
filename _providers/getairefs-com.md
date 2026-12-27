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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Airefs Agentic Access
  operation_count: 2
  slug: getairefs-com-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.getairefs.com
  baseurl_source: declared
  description: The Events API from Airefs — 2 operation(s) for events.
  name: Airefs Events API
  slug: getairefs-com-events-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/getairefs-com/agentic-access/getairefs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getairefs-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getairefs-com/plans/getairefs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getairefs-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getairefs-com/rules/getairefs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getairefs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getairefs-com/vocabulary/getairefs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getairefs-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getairefs-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getairefs-com/errors/getairefs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getairefs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getairefs-com/conformance/getairefs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getairefs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getairefs-com/llms/getairefs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getairefs-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getairefs-com/well-known/getairefs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getairefs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getairefs-com/hosts/getairefs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getairefs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getairefs-com/vendors/getairefs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getairefs-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getairefs.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://getairefs.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.getairefs.com/auth/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://getairefs.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://getairefs.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://getairefs.com/docs/quickstart/index
- group: auth
  href: https://artifacts.apis.io/getairefs-com/security/getairefs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getairefs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getairefs.com/
created: '2026-11-09'
description: Airefs provides AI search analytics for agencies, tracking client AI search visibility across platforms like ChatGPT, Google AI Overview, and Perplexity. It offers prompt tracking, AI crawler analytics, and AI traffic analytics, helping brands monitor and improve their AI-driven presence. Pricing starts at $49/month for unlimited clients.
image: https://getairefs.com/og/default.png
layout: provider
modified: '2026-11-09'
name: Airefs
nav: Providers
network: true
overview: 'Airefs publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Events API. Tagged areas include AI search analytics, Agency Tools, Brand Monitoring, AI Visibility, and Share of voice.


  The Airefs catalog on APIs.io includes 1 Spectral governance ruleset.


  Airefs'' developer surface includes pricing, documentation, engineering blog, getting-started guide, and 15 more developer resources.'
plans:
- name: Airefs Plans Pricing
  plan_count: 7
  slug: getairefs-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Airefs API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: getairefs-com-rules
score:
  band: thin
  composite: 38.0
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
    base: 38.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.95
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 48.7
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 38.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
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
screenshot: https://apis.io/screenshots/getairefs-com/getairefs-com-2026-12-08T211944.png
security:
- kind: domain-security
  name: Airefs Domain Security
  slug: getairefs-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: events
  slug: getairefs-com-events
  url: https://artifacts.apis.io/getairefs-com/skills/getairefs-com-events.md
slug: getairefs-com
tags:
- AI search analytics
- Agency Tools
- Brand Monitoring
- AI Visibility
- Share of voice
website: https://getairefs.com/
---
