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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MarkupBase MCP provides a collaborative review protocol for versioned artifacts.
  name: MarkupBase MCP
  slug: markupbase-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/markupbase-com/plans/markupbase-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/markupbase-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/markupbase-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/markupbase-com/llms/markupbase-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/markupbase-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/markupbase-com/well-known/markupbase-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/markupbase-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/markupbase-com/hosts/markupbase-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/markupbase-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/markupbase-com/vendors/markupbase-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/markupbase-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://markupbase.com/security/
- group: auth
  href: https://artifacts.apis.io/markupbase-com/security/markupbase-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/markupbase-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/markupbase-com/security/markupbase-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/markupbase-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://markupbase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://markupbase.com/mcp/
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.markupbase.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://markupbase.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://markupbase.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://markupbase.com/privacy/
coverage:
  checked: '2026-11-18'
  detail: MCP documentation page renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 401
    url: https://mcp.markupbase.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: MarkupBase provides a collaborative platform for reviewing and managing Markdown and HTML artifacts with both people and AI agents. The service enables shared review spaces where content is versioned, comments are attached to exact passages, and decisions are recorded for auditability. It supports asynchronous collaboration, integrates with autonomous agents via its MCP (Markup Collaboration Protocol), and offers features such as role‑based access, content ownership, and secure storage. MarkupBase is operated by Eireann Software Services and targets teams needing transparent, traceable review workflows for documentation, code snippets, and other rich text assets.
image: https://markupbase.com/og-image.png
layout: provider
modified: '2026-11-17'
name: MarkupBase
nav: Providers
network: true
overview: 'MarkupBase is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Review, Markdown, HTML, and AI Agents.


  MarkupBase''s developer surface includes documentation, API reference, pricing, and 12 more developer resources.'
plans:
- name: MarkupBase Plans Pricing
  plan_count: 2
  slug: markupbase-com-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 20.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 19.1
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/markupbase-com/markupbase-com-2026-12-08T230225.png
security:
- kind: domain-security
  name: MarkupBase Domain Security
  slug: markupbase-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MarkupBase Vulnerability Disclosure
  slug: markupbase-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: markupbase-com
tags:
- Collaboration
- Review
- Markdown
- HTML
- AI Agents
website: https://markupbase.com/
---
