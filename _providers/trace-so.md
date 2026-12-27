---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/trace-so/hosts/trace-so-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trace-so-hosts.yml
- group: build
  href: https://artifacts.apis.io/trace-so/integrations/trace-so-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trace-so-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/trace-so/security/trace-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trace-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trace.so/
- group: company
  title: ''
  type: Blog
  url: https://www.trace.so/blog/ai-agents-are-working-roi-isnt
- group: operate
  title: ''
  type: Contact
  url: https://www.trace.so/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.trace.so/waitlist
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trace.so/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trace.so/legal/terms-and-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trace-so/
- group: other
  title: ''
  type: X
  url: https://x.com/trace_so
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.trace.so/legal/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Trace is a beta, waitlist-only Framer marketing site (www.trace.so) with a contact form and no docs, API reference, SDK or developer host; api.trace.so, docs.trace.so and developers.trace.so do not resolve.
  evidence:
  - status: 200
    url: https://www.trace.so/
  - status: 200
    url: https://www.trace.so/waitlist
  - status: 404
    url: https://www.trace.so/pricing
  - status: 200
    url: https://www.trace.so/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Trace is a Y Combinator-backed AI orchestration platform for operations teams, currently in beta. It connects to the tools a company already uses (Slack, Notion, Jira, Google Drive, HubSpot), maps how work flows between departments into a context graph, and routes each task to the right worker, an AI agent or a person, with approval gates, SLA monitoring and human review of low-confidence agent output. Access is through a waitlist and a contact form; Trace publishes no public API, developer documentation or SDK.
image: https://framerusercontent.com/images/SjKqw2ZVs89ks4u4XMd7QVWc0c.png
layout: provider
modified: '2026-12-24'
name: Trace
nav: Providers
network: true
overview: 'Trace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Workflow Automation, and Orchestration.


  Trace''s developer surface includes engineering blog, signup flow, and 10 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trace Domain Security
  slug: trace-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trace-so
tags:
- Company
- Artificial Intelligence
- AI Agents
- Workflow Automation
- Orchestration
- Y Combinator
website: https://www.trace.so/
---
