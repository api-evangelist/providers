---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: IBO AI Agentic Access
  operation_count: 9
  slug: ibouniverse-com-agentic-access
  summary_line: 9 operations · 6 acting
api_count: 1
apis:
- baseURL: https://ibouniverse.com
  baseurl_source: declared
  description: The Brief API from IBO AI — 2 operation(s) for brief.
  name: IBO AI Brief API
  slug: ibouniverse-com-brief-api
- baseURL: https://ibouniverse.com
  baseurl_source: declared
  description: The Checkout API from IBO AI — 1 operation(s) for checkout.
  name: IBO AI Checkout API
  slug: ibouniverse-com-checkout-api
- baseURL: https://ibouniverse.com
  baseurl_source: declared
  description: The Inquiry API from IBO AI — 2 operation(s) for inquiry.
  name: IBO AI Inquiry API
  slug: ibouniverse-com-inquiry-api
- baseURL: https://ibouniverse.com
  baseurl_source: declared
  description: The Oauth API from IBO AI — 1 operation(s) for oauth.
  name: IBO AI OAuth API
  slug: ibouniverse-com-oauth-api
- baseURL: https://ibouniverse.com
  baseurl_source: declared
  description: The Offers API from IBO AI — 1 operation(s) for offers.
  name: IBO AI Offers API
  slug: ibouniverse-com-offers-api
- baseURL: https://ibouniverse.com
  baseurl_source: declared
  description: The Order API from IBO AI — 2 operation(s) for order.
  name: IBO AI Order API
  slug: ibouniverse-com-order-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/ibouniverse-com/capabilities/ibouniverse-com-capability-edges.yml
  title: IBO AI Business Capability Map
  type: CapabilityMap
  url: capabilities/ibouniverse-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ibouniverse-com/agentic-access/ibouniverse-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ibouniverse-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ibouniverse-com/rules/ibouniverse-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ibouniverse-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/ibouniverse-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ibouniverse-com/errors/ibouniverse-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ibouniverse-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ibouniverse-com/conformance/ibouniverse-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ibouniverse-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ibouniverse-com/llms/ibouniverse-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ibouniverse-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ibouniverse-com/well-known/ibouniverse-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ibouniverse-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ibouniverse-com/hosts/ibouniverse-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ibouniverse-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ibouniverse-com/vendors/ibouniverse-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ibouniverse-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ibouniverse.com/privacy
- group: auth
  href: https://artifacts.apis.io/ibouniverse-com/security/ibouniverse-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ibouniverse-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ibouniverse.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ibouniverse.com/.well-known/agent-skills/index.json
created: '2026-11-11'
description: IBO AI is an AI-native film studio that creates cinematic campaign films and images for businesses and brands. From concept and storyboard through AI production, editing, sound, and delivery, IBO leverages artificial intelligence to streamline the creative process, offering fast, high‑quality visual content tailored to marketing needs.
image: https://ibouniverse.com/og-image.png
layout: provider
modified: '2026-11-11'
name: IBO AI
nav: Providers
network: true
overview: 'IBO AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Brief API, Checkout API, Inquiry API, and 3 more. Tagged areas include Artificial Intelligence, Film, Production, Creative, and Marketing.


  The IBO AI catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: IBO AI API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: ibouniverse-com-rules
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.37
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 49.3
    developer_ergonomics: 1.7
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ibouniverse-com/ibouniverse-com-2026-12-08T215742.png
security:
- kind: domain-security
  name: IBO AI Domain Security
  slug: ibouniverse-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 1
skills:
- name: get-order
  slug: ibouniverse-com-get-order
  url: https://artifacts.apis.io/ibouniverse-com/skills/ibouniverse-com-get-order.md
slug: ibouniverse-com
tags:
- Artificial Intelligence
- Film
- Production
- Creative
- Marketing
website: https://ibouniverse.com/
---
