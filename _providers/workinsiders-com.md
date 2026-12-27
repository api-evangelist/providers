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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Work Insiders API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Work Insiders API
  slug: workinsiders-com-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/workinsiders-com/capabilities/workinsiders-com-capability-edges.yml
  title: Work Insiders Business Capability Map
  type: CapabilityMap
  url: capabilities/workinsiders-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/workinsiders-com/rules/workinsiders-com-rules.yml
  title: ''
  type: Spectral
  url: rules/workinsiders-com-rules.yml
- group: design
  href: https://artifacts.apis.io/workinsiders-com/vocabulary/workinsiders-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workinsiders-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/workinsiders-com/conformance/workinsiders-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workinsiders-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/workinsiders-com/llms/workinsiders-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workinsiders-com-llms.txt
- group: other
  href: https://artifacts.apis.io/workinsiders-com/hosts/workinsiders-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workinsiders-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://workinsiders.com/terms-conditions-for-workinsiders-com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workinsiders.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://workinsiders.com/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://workinsiders.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://workinsiders.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://workinsiders.com/onboarding/
- group: auth
  href: https://artifacts.apis.io/workinsiders-com/security/workinsiders-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workinsiders-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://workinsiders.com/
coverage:
  checked: '2026-11-29'
  detail: The provider's website offers documentation but no publicly accessible OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://workinsiders.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Work Insiders is an independent directory of recruiting, lead generation and HR software. It lists over 1,000 live products with plain summaries, pricing, free‑tier status and badges for first‑party MCP servers. The site also offers free recruiter tools, an AI Recruiting Academy with lessons and prompts, and AI agents for recruiters. Operated by Cooped Up Life LLC, it provides daily tech news, a weekly email digest, and does not sell rankings or use affiliate links.
image: https://workinsiders.com/wp-content/uploads/2026/11/zaXu6NdCka.png
layout: provider
modified: '2026-11-28'
name: Work Insiders
nav: Providers
network: true
overview: 'Work Insiders is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Work Insiders catalog on APIs.io includes 1 Spectral governance ruleset.


  Work Insiders'' developer surface includes changelog, engineering blog, getting-started guide, and 11 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Work Insiders API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: workinsiders-com-rules
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 19.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.78
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Work Insiders Domain Security
  slug: workinsiders-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: workinsiders-com
tags:
- Company
website: https://workinsiders.com/
---
