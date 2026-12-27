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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Piloxa Agentic Access
  operation_count: 4
  slug: piloxa-com-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://piloxa.com
  baseurl_source: declared
  description: The Check API from Piloxa — 1 operation(s) for check.
  name: Piloxa Check API
  slug: piloxa-com-check-api
- baseURL: https://piloxa.com
  baseurl_source: declared
  description: The Letters API from Piloxa — 1 operation(s) for letters.
  name: Piloxa Letters API
  slug: piloxa-com-letters-api
- baseURL: https://piloxa.com
  baseurl_source: declared
  description: The Quote API from Piloxa — 1 operation(s) for quote.
  name: Piloxa Quote API
  slug: piloxa-com-quote-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/piloxa-com/agentic-access/piloxa-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/piloxa-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/piloxa-com/plans/piloxa-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/piloxa-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/piloxa-com/rules/piloxa-com-rules.yml
  title: ''
  type: Spectral
  url: rules/piloxa-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/piloxa-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/piloxa-com/errors/piloxa-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/piloxa-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/piloxa-com/conformance/piloxa-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/piloxa-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/piloxa-com/llms/piloxa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/piloxa-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/piloxa-com/well-known/piloxa-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/piloxa-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/piloxa-com/hosts/piloxa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/piloxa-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/piloxa-com/security/piloxa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/piloxa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://piloxa.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://piloxa.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://piloxa.com/agent-capabilities.json
- group: docs
  title: ''
  type: APIReference
  url: https://piloxa.com/agent-capabilities.json
- group: commercial
  title: ''
  type: Pricing
  url: https://piloxa.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://piloxa.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://piloxa.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://piloxa.com/terms
created: '2026-11-21'
description: Piloxa provides an AI‑powered certified mail service that lets users generate letters with popular large language models (ChatGPT, Claude, Gemini, Grok) and have them printed, mailed via USPS Certified Mail, tracked, and stored with immutable proof of delivery. The platform offers a simple web interface, pricing per letter, and developer tools for integration, targeting businesses and developers needing reliable, legally‑recognizable mailing of AI‑generated documents.
image: https://piloxa.com/social-card.svg
layout: provider
modified: '2026-11-21'
name: Piloxa
nav: Providers
network: true
overview: 'Piloxa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Check API, Letters API, and Quote API. Tagged areas include Company, Artificial Intelligence, Mail, Certified, and Developers.


  The Piloxa catalog on APIs.io includes 1 Spectral governance ruleset.


  Piloxa''s developer surface includes documentation, API reference, pricing, support, and 14 more developer resources.'
plans:
- name: Piloxa Plans Pricing
  plan_count: 5
  slug: piloxa-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Piloxa API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: piloxa-com-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.54
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 32.0
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Piloxa Domain Security
  slug: piloxa-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: piloxa-com-send-certified-letter
  slug: piloxa-com-send-certified-letter
  url: https://artifacts.apis.io/piloxa-com/skills/piloxa-com-send-certified-letter.md
slug: piloxa-com
tags:
- Company
- Artificial Intelligence
- Mail
- Certified
- Developers
website: https://piloxa.com/
---
