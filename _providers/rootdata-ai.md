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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Root Data provides an AI‑powered analytics API for Open Dental data, offering KPI dashboards and practice insights.
  name: Root Data API
  slug: root-data-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rootdata-ai/llms/rootdata-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rootdata-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/rootdata-ai/a2a/rootdata-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rootdata-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rootdata-ai/well-known/rootdata-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rootdata-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rootdata-ai/hosts/rootdata-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rootdata-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rootdata.ai/help/terms
- group: operate
  title: ''
  type: Support
  url: https://rootdata.ai/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rootdata.ai/help/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://rootdata.ai/press
- group: auth
  href: https://artifacts.apis.io/rootdata-ai/security/rootdata-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rootdata-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rootdata.ai/
- group: company
  title: ''
  type: Blog
  url: https://rootdata.ai/blog
- group: learn
  title: ''
  type: Tutorials
  url: https://rootdata.ai/tutorials
- group: operate
  title: ''
  type: FAQ
  url: https://rootdata.ai/faq
- group: company
  title: ''
  type: About
  url: https://rootdata.ai/about
- group: operate
  title: ''
  type: Contact
  url: https://rootdata.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://rootdata.ai/general/onboarding
coverage:
  checked: '2026-11-23'
  detail: Root Data's documentation pages are public but provide no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract files.
  evidence:
  - status: 200
    url: https://rootdata.ai/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Root Data is the AI‑powered Open Dental analytics platform and AI practice coach for dentists and DSOs. It turns Open Dental data into KPI dashboards, reporting insights, and clear growth actions in minutes, helping dental practices and DSOs improve performance and patient care.
image: https://rootdata.ai/root-data-icon-logo-512.webp
layout: provider
modified: '2026-11-23'
name: Root Data
nav: Providers
network: true
overview: 'Root Data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Dental, Analytics, Healthcare, and Software-as-a-Service.


  Root Data''s developer surface includes support, engineering blog, FAQ, signup flow, and 12 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 13.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 13.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Root Data Domain Security
  slug: rootdata-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rootdata-ai
tags:
- Artificial Intelligence
- Dental
- Analytics
- Healthcare
- Software-as-a-Service
website: https://rootdata.ai/
---
